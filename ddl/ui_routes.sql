-- DDL for ui_routes


CREATE TABLE ui_routes (
    id SERIAL PRIMARY KEY,
    page_name VARCHAR(100) NOT NULL,
    display_name VARCHAR(100),
    route_name VARCHAR(200),
    route_display_name VARCHAR(200),
    route_description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);


CREATE TABLE ui_route_sections (
    id SERIAL PRIMARY KEY,
    route_id INTEGER REFERENCES ui_routes(id),
    section_name VARCHAR(100) NOT NULL,
    section_display_name VARCHAR(200),
    section_description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);


CREATE TABLE ui_route_actions (
    id SERIAL PRIMARY KEY,
    section_id INTEGER REFERENCES ui_route_sections(id),
    action_name VARCHAR(100) NOT NULL,
    action_display_name VARCHAR(200),
    action_description TEXT,
    condition JSONB,
    condition_display_name VARCHAR(200),
    condition_description TEXT,
    permission_group VARCHAR(100),
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);

-- DML for ui_routes
INSERT INTO ui_routes (page_name, display_name, route_name) VALUES
('pipeline', 'Pipeline Management', '/project/pipeline/form'),
('pipeline2', 'Pipeline Management2', '/project/pipeline/form2'),
('aiservices', 'AI Services', 'apps/module/ai_services'),
('architects', 'AI Architects', 'apps/module/ai_architects');
-- Add DML for sections and actions as needed