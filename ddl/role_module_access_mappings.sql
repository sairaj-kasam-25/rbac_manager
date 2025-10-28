-- DDL for role_module_access_mappings


CREATE TABLE roles (
    id SERIAL PRIMARY KEY,
    role_name VARCHAR(100) UNIQUE NOT NULL,
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);



CREATE TABLE modules (
    id SERIAL PRIMARY KEY,
    module_name VARCHAR(100) UNIQUE NOT NULL,
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);



CREATE TABLE ui_view_permission_groups (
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



CREATE TABLE api_permission_groups_ref (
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



CREATE TABLE role_module_access_mappings (
    id SERIAL PRIMARY KEY,
    role_id INTEGER REFERENCES roles(id),
    module_id INTEGER REFERENCES modules(id),
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);



CREATE TABLE role_ui_view_permission_groups (
    id SERIAL PRIMARY KEY,
    role_id INTEGER REFERENCES roles(id),
    group_id INTEGER REFERENCES ui_view_permission_groups(id),
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);



CREATE TABLE role_api_permission_groups (
    id SERIAL PRIMARY KEY,
    role_id INTEGER REFERENCES roles(id),
    group_id INTEGER REFERENCES api_permission_groups_ref(id),
    display_name VARCHAR(200),
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);

-- DML for role_module_access_mappings
INSERT INTO roles (role_name) VALUES
('admin_verity'),
('org_admin'),
('qa'),
('ai_developer'),
('ai_architect'),
('platform_admin'),
('auditor'),
('super_admin');

INSERT INTO modules (module_name) VALUES
('infra_hub'),
('ai_governance'),
('gen_bi'),
('gen_ai_studio'),
('verity'),
('agentic_ai'),
('ai_workbench'),
('data_studio');

INSERT INTO ui_view_permission_groups (group_name) VALUES
('aiservices_view'),
('architect_edit'),
('project'),
('admin'),
('business');

INSERT INTO api_permission_groups_ref (group_name) VALUES
('workspace_edit_verity'),
('usermanagement_view'),
('dashboard_view'),
('projectmngt_edit'),
('projectmngt_view'),
('workspace_view'),
('project_edit'),
('workspace_edit'),
('dashboard_metrics_view');

-- Example DML for mapping tables (partial, for illustration)
INSERT INTO role_module_access_mappings (role_id, module_id) VALUES
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM modules WHERE module_name='infra_hub')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM modules WHERE module_name='ai_governance')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM modules WHERE module_name='gen_bi'));
-- Add all other mappings similarly

INSERT INTO role_ui_view_permission_groups (role_id, group_id) VALUES
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM ui_view_permission_groups WHERE group_name='aiservices_view')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM ui_view_permission_groups WHERE group_name='architect_edit'));
-- Add all other mappings similarly

INSERT INTO role_api_permission_groups (role_id, group_id) VALUES
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM api_permission_groups_ref WHERE group_name='workspace_edit_verity')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM api_permission_groups_ref WHERE group_name='usermanagement_view')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM api_permission_groups_ref WHERE group_name='dashboard_view')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_edit'));
-- Add all other mappings similarly