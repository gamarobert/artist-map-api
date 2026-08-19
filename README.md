# Artist Map API
Backend for artist map web app (in progress)


## Stack
FastAPI, SQLAlchemy with Alembic, Postgres/PostGIS, Supabase storage


## Setup
`git clone`\
`uv sync`\
`cp .env.example .env`\
`alembic upgrade head`\
`uv run fastapi dev`


|method|endpoint|description|
|---|---|---|
|POST|`/users`|Create a user|
|GET|`/users/{username}`| Get a user by username|
|GET|`/users/{user_id}/artworks`|List a user's artworks (paginated)|
|POST|`/users/{user_id}/artworks`|Upload an artwork (multipart/form)|


`/docs` for openapi spec.
