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