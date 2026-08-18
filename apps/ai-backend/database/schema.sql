CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE categories (id SERIAL PRIMARY KEY, name VARCHAR(50) NOT NULL UNIQUE, slug VARCHAR(50) NOT NULL UNIQUE, description TEXT);
CREATE TABLE series (id SERIAL PRIMARY KEY, category_id INT NOT NULL REFERENCES categories(id) ON DELETE CASCADE, name VARCHAR(100) NOT NULL, slug VARCHAR(100) NOT NULL UNIQUE);
CREATE TABLE products (id UUID PRIMARY KEY DEFAULT gen_random_uuid(), series_id INT NOT NULL REFERENCES series(id) ON DELETE RESTRICT, name VARCHAR(150) NOT NULL, slug VARCHAR(150) NOT NULL UNIQUE, process VARCHAR(100), tasting_notes TEXT[] NOT NULL, description TEXT, roast_profile VARCHAR(50), image_url TEXT, is_active BOOLEAN DEFAULT TRUE, created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE product_variants (id UUID PRIMARY KEY DEFAULT gen_random_uuid(), product_id UUID NOT NULL REFERENCES products(id) ON DELETE CASCADE, weight_grams INT NOT NULL, weight_label VARCHAR(20) NOT NULL, price DECIMAL(12,2) NOT NULL, stock INT NOT NULL DEFAULT 20, created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE coffee_knowledge (id UUID PRIMARY KEY DEFAULT gen_random_uuid(), product_id UUID REFERENCES products(id) ON DELETE CASCADE, document_chunk TEXT NOT NULL, metadata JSONB, embedding vector(768), created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP);
CREATE INDEX idx_coffee_knowledge_embedding ON coffee_knowledge USING hnsw (embedding vector_cosine_ops);
