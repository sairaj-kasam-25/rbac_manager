-- DDL for ui_views_permission_groups

CREATE TABLE ui_views (
    id SERIAL PRIMARY KEY,
    view_name VARCHAR(100) UNIQUE NOT NULL,
    displayname VARCHAR(100),
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);

CREATE TABLE ui_views_permission_groups (
    id SERIAL PRIMARY KEY,
    view_id INTEGER REFERENCES ui_views(id),
    permission_group VARCHAR(100) NOT NULL,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);

-- DML for ui_views_permission_groups
INSERT INTO ui_views (view_name, displayname) VALUES
('admin', 'Admin'),
('project', 'Project'),
('business', 'Business');

INSERT INTO ui_views_permission_groups (view_id, permission_group) VALUES
((SELECT id FROM ui_views WHERE view_name='admin'), 'pipeline_page_view'),
((SELECT id FROM ui_views WHERE view_name='admin'), 'aiservices_view'),
((SELECT id FROM ui_views WHERE view_name='project'), 'architect_edit'),
((SELECT id FROM ui_views WHERE view_name='business'), 'aiservices_view');