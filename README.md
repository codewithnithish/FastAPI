# FastAPI Practice Project

This is a practice project for learning **FastAPI** with **SQLAlchemy** and **PostgreSQL**.

## Project Structure

```text
Backend/
├── app.py                              # FastAPI application and product CRUD routes
├── config/
│   └── databaseConfig.py               # SQLAlchemy engine and session configuration
├── database_models/
│   └── product_entity.py               # SQLAlchemy ORM model (product table)
└── pydantic_models/
    └── product.py                      # Pydantic request/response schema
```

## API Endpoints

- `GET /products` — List all products from PostgreSQL
- `GET /product/{id}` — Get a product by ID
- `POST /product` — Add a new product
- `PUT /product/{id}` — Update an existing product by ID
- `DELETE /product/{id}` — Delete a product by ID

## Running Locally

1. Activate the virtual environment:

   ```bash
   source ./FastAPIENV/bin/activate
   ```

2. Start the Uvicorn development server:

   ```bash
   uvicorn Backend.app:app --reload
   ```

3. Open Swagger UI in your browser at `http://127.0.0.1:8000/docs`.
