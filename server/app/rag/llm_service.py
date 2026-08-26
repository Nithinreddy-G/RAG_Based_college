import re
import json
import httpx
from typing import List, Optional
from app.config.settings import settings
from app.rag.retriever import RetrievedChunk

class LLMService:
    def __init__(self):
        self.provider = settings.LLM_PROVIDER.lower()

    async def generate_answer(
        self,
        system_prompt: str,
        user_prompt: str,
        chunks: List[RetrievedChunk],
        question: str
    ) -> str:
        # 1. Check if configured for external cloud / local LLM
        if settings.OPENAI_API_KEY and (self.provider == "openai" or self.provider == "fallback"):
            res = await self._call_openai(system_prompt, user_prompt)
            if res:
                return res

        if settings.GROQ_API_KEY and (self.provider == "groq" or self.provider == "fallback"):
            res = await self._call_groq(system_prompt, user_prompt)
            if res:
                return res

        if settings.GEMINI_API_KEY and (self.provider == "gemini" or self.provider == "fallback"):
            res = await self._call_gemini(system_prompt, user_prompt)
            if res:
                return res

        if self.provider == "ollama":
            res = await self._call_ollama(system_prompt, user_prompt)
            if res:
                return res

        # 2. High-precision Grounded Context Synthesizer
        return self._synthesize_fallback(chunks, question)

    async def _call_openai(self, system_prompt: str, user_prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": settings.OPENAI_MODEL,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        "temperature": 0.1
                    }
                )
                if response.status_code == 200:
                    data = response.json()
                    return data["choices"][0]["message"]["content"].strip()
                else:
                    print(f"[LLM OpenAI Error] HTTP {response.status_code}: {response.text}")
        except Exception as e:
            print(f"[LLM OpenAI Exception] {e}")
        return ""

    async def _call_groq(self, system_prompt: str, user_prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {settings.GROQ_API_KEY}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": settings.GROQ_MODEL,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        "temperature": 0.1
                    }
                )
                if response.status_code == 200:
                    data = response.json()
                    return data["choices"][0]["message"]["content"].strip()
                else:
                    print(f"[LLM Groq Error] HTTP {response.status_code}: {response.text}")
        except Exception as e:
            print(f"[LLM Groq Exception] {e}")
        return ""

    async def _call_gemini(self, system_prompt: str, user_prompt: str) -> str:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{settings.GEMINI_MODEL}:generateContent?key={settings.GEMINI_API_KEY}"
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    url,
                    headers={"Content-Type": "application/json"},
                    json={
                        "systemInstruction": {"parts": [{"text": system_prompt}]},
                        "contents": [{"parts": [{"text": user_prompt}]}],
                        "generationConfig": {"temperature": 0.1}
                    }
                )
                if response.status_code == 200:
                    data = response.json()
                    return data["candidates"][0]["content"]["parts"][0]["text"].strip()
                else:
                    print(f"[LLM Gemini Error] HTTP {response.status_code}: {response.text}")
        except Exception as e:
            print(f"[LLM Gemini Exception] {e}")
        return ""

    async def _call_ollama(self, system_prompt: str, user_prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=45.0) as client:
                response = await client.post(
                    f"{settings.OLLAMA_BASE_URL}/api/chat",
                    json={
                        "model": settings.OLLAMA_MODEL,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        "stream": False,
                        "options": {"temperature": 0.1}
                    }
                )
                if response.status_code == 200:
                    data = response.json()
                    return data["message"]["content"].strip()
        except Exception as e:
            print(f"[LLM Ollama Exception] {e}")
        return ""

    def _synthesize_fallback(self, chunks: List[RetrievedChunk], question: str) -> str:
        """
        High-Precision Context Synthesizer:
        Formats exact relevant paragraphs from the college knowledge base with clean bullet points.
        """
        if not chunks:
            return "I couldn't find this information in the college knowledge base."

        # Extract keywords
        raw_words = re.findall(r"\w+", question.lower())
        stop_words = {
            "what", "is", "the", "are", "when", "how", "for", "in", "of", "to", "a",
            "an", "do", "does", "can", "i", "about", "there", "any", "tell", "me",
            "give", "info", "information", "details", "please", "rules", "policy", "explain"
        }
        keywords = [w for w in raw_words if w not in stop_words and len(w) > 2]
        keyword_set = set(keywords)

        # Collect distinct lines / bullet items
        scored_items = []
        for chunk in chunks[:3]:
            # Clean decorative header bars
            clean_content = re.sub(r"={3,}|-{3,}|\*{3,}", "", chunk.content)
            # Split by dashes or newlines
            raw_elements = re.split(r"(?:(?<=\w)\s+-\s+|\n+)", clean_content)

            for el in raw_elements:
                el_clean = el.strip().lstrip("-• ")
                if len(el_clean) < 12 or el_clean.startswith("COLLEGE") or el_clean.startswith("CENTRAL LIBRARY RULES") or el_clean.startswith("ACADEMIC"):
                    continue

                el_lower = el_clean.lower()
                overlap = sum(1 for kw in keyword_set if kw in el_lower)
                has_numbers = bool(re.search(r"\d+", el_clean))

                score = (overlap * 3.0) + (1.0 if has_numbers else 0.0)
                if re.match(r"^\d+\.\s+[A-Z]", el_clean):
                    score += 2.0

                scored_items.append((score, el_clean, chunk.document_name, chunk.page_number))

        # Sort items by relevance
        scored_items.sort(key=lambda x: x[0], reverse=True)

        selected_lines = []
        seen = set()
        for score, line, doc, page in scored_items:
            # Normalize for deduplication
            key = re.sub(r"\W+", "", line[:40].lower())
            if key in seen:
                continue
            seen.add(key)

            if re.match(r"^\d+\.\s+", line):
                # Section heading
                selected_lines.append(f"\n### {line}")
            else:
                # Bullet item
                selected_lines.append(f"• {line}")

            if len(selected_lines) >= 7:
                break

        if not selected_lines:
            best_chunk = chunks[0]
            clean_body = re.sub(r"={3,}|-{3,}", "", best_chunk.content).strip()
            return f"According to **{best_chunk.document_name}**:\n\n{clean_body}"

        primary_doc = chunks[0].document_name
        primary_page = chunks[0].page_number
        body_text = "\n".join(selected_lines).strip()

        return (
            f"Here is the official information from **{primary_doc}** (Page {primary_page}):\n\n"
            f"{body_text}"
        )

llm_service = LLMService()
