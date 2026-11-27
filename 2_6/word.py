from fastapi import FastAPI, HTTPException   # FastAPI 앱과 에러 응답 도구 가져오기
from pydantic import BaseModel               # 데이터 모양을 정의하는 도구 가져오기

app = FastAPI()                              # FastAPI 앱 만들기

class Word(BaseModel):                       # 단어 데이터의 모양 정의
    word: str                                # 단어 (예: apple)
    meaning: str                             # 뜻 (예: 사과)

words: dict[int, Word] = {}                  # 단어장 저장소: 키는 id, 값은 Word

@app.get("/words")                           # GET /words: 단어장 목록 보기
def list_words():
    return words

@app.post("/words")                          # POST /words: 새 단어 저장
def create_word(word: Word):
    new_id = max(words, default=0) + 1       # 가장 큰 id + 1 (비어 있으면 1)
    words[new_id] = word                     # 저장
    return {"id": new_id, "word": word.word, "meaning": word.meaning}

@app.delete("/words/{id}")                   # DELETE /words/3: 해당 번호 단어 삭제
def delete_word(id: int):
    if id not in words:                      # 없는 번호면
        raise HTTPException(404, "없는 ID")  # 404 에러 응답
    word = words.pop(id)                     # 꺼내면서 삭제
    return {"id": id, **word.model_dump()}   # 삭제한 단어 정보 응답