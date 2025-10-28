-- DDL for api_routes


CREATE TABLE api_projects (
    id SERIAL PRIMARY KEY,
    api_projectid VARCHAR(100) UNIQUE NOT NULL,
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);


CREATE TABLE api_routes (
    id SERIAL PRIMARY KEY,
    project_id INTEGER REFERENCES api_projects(id),
    route_key VARCHAR(100) NOT NULL,
    path VARCHAR(200) NOT NULL,
    method VARCHAR(20),
    match_type VARCHAR(20),
    condition JSONB,
    route_display_name VARCHAR(200),
    route_description TEXT,
    condition_display_name VARCHAR(200),
    condition_description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);

-- DML for api_routes
INSERT INTO api_projects (api_projectid) VALUES ('paas-be'), ('infra-be');
-- Add DML for api_routes as needed