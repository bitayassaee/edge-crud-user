import logging
from bclib import edge

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_app():
    options = {
        "http": "localhost:8080",  
        "router": "restful"
    }
    return edge.from_options(options)

app = create_app()

# تعریف دیتابیس لیستی
users_db = []

@app.restful_handler("", method="GET")
def hello_handler(context: edge.RESTfulContext):
    logger.info("Received request at /api/hello")
    return {
    "status": "success",
    "message": "Welcome to the Edge CRUD API!",
}

@app.restful_handler("users", method="POST")
async def create_user_api(ctx: edge.RESTfulContext):
    data = ctx.body
    if not data or not all(k in data for k in ("name", "family", "birth_date")):
        ctx.status_code = 400
        return {"error": "Missing required fields: name, family, birth_date"}

    for user in users_db:
        if user["name"] == data["name"] and user["family"] == data["family"]:
            ctx.status_code = 409
            return {"error": "User already exists"}

    user = {
        "id": len(users_db) + 1,
        "name": data["name"],
        "family": data["family"],
        "birth_date": data["birth_date"]
    }
    users_db.append(user)
    ctx.status_code = 201
    return {"message": "User created", "user": user}

@app.restful_handler("users", method="GET")
async def get_users_api(ctx: edge.RESTfulContext):
    return {"users": users_db}

if __name__ == "__main__":
    try:
        logger.info("Starting Edge HTTP Server on port 8080...")
        app.listening()
    except KeyboardInterrupt:
        logger.info("Server stopped by user.")
    except Exception as e:
        logger.error(f"Critical server error: {e}")
