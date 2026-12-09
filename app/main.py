from fastapi import FastAPI, HTTPException, Request
from routers.subject import subjectRouter
from routers.auth import authRouter
from routers.topic import topicRouter
from routers.subTopic import subTopicRouter
from routers.progress import progressRouter
from fastapi.responses import JSONResponse

app = FastAPI(title="Student Study Progress Tracker API")

@app.exception_handler(HTTPException)
def custom_http_exception_handler(request : Request, exc : HTTPException) :
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status" : False,
            "message" : exc.detail,
            "data" : None
        }
    )

app.include_router(subjectRouter)
app.include_router(authRouter)
app.include_router(topicRouter)
app.include_router(subTopicRouter)
app.include_router(progressRouter)