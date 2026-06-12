from fastapi import FastAPI
app=FastAPI(title="ECE Knowledge Assistant")
@app.get("/")
def root(): return {"status":"running"}
