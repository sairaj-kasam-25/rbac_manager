-- DDL for ui_user_roles

CREATE TABLE ui_user_roles (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    displayname VARCHAR(100) NOT NULL,
    description TEXT,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);

-- DML for ui_user_roles
INSERT INTO ui_user_roles (name, displayname, description) VALUES
('org_admin', 'Org Admin', 'Admin Operations'),
('auditor', 'Auditor', 'Responsible for Audit'),
('platform_admin', 'Platform Admin', 'Responsible for Audit'),
('ai_architect', 'AI Architect', 'Responsible for designing AI architectures'),
('admin', 'Admin', 'Responsible for designing AI architectures'),
('ai_developer', 'AI Developer', 'Responsible for Developing AI stuff'),
('qa', 'QA', 'Responsible for Testing Application'),
('super_admin', 'Super Admin', 'Super admin for all roles and permissions');