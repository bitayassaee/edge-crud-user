from app.user.service import add_user, list_users

def register_routes(app):
    # POST /users
    @app.restful_handler("users", method="POST")
    async def create_user_api(ctx):
        data = ctx.body
        success, error = add_user(
            data.get("name"),
            data.get("family"),
            data.get("birth_date")
        )
        if not success:
            ctx.status_code = 409
            return {"error": error}
        ctx.status_code = 201
        return {"message": "User created"}

    # GET /users
    @app.restful_handler("users", method="GET")
    async def get_users_api(ctx):
        return list_users()
