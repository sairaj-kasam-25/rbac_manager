-- DDL for ui_permission_groups


CREATE TABLE ui_permission_groups (
    id SERIAL PRIMARY KEY,
    group_name VARCHAR(100) UNIQUE NOT NULL,
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);


CREATE TABLE ui_permission_group_pages (
    id SERIAL PRIMARY KEY,
    group_id INTEGER REFERENCES ui_permission_groups(id),
    page_name VARCHAR(100) NOT NULL,
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);


CREATE TABLE ui_permission_group_sections (
    id SERIAL PRIMARY KEY,
    group_id INTEGER REFERENCES ui_permission_groups(id),
    page_name VARCHAR(100) NOT NULL,
    section_name VARCHAR(100) NOT NULL,
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);


CREATE TABLE ui_permission_group_actions (
    id SERIAL PRIMARY KEY,
    group_id INTEGER REFERENCES ui_permission_groups(id),
    page_name VARCHAR(100) NOT NULL,
    section_name VARCHAR(100) NOT NULL,
    action_name VARCHAR(100) NOT NULL,
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);

-- DML for ui_permission_groups
INSERT INTO ui_permission_groups (group_name) VALUES
('pipeline_page_view'),
('aiservices_view'),
('aiservices_edit'),
('architect_edit'),
('aiservices_edit_undeploy');
-- Add DML for pages, sections, actions as needed