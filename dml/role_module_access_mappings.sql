-- DML for role_module_access_mappings
-- Roles
INSERT INTO roles (role_name) VALUES
('admin_verity'),
('org_admin'),
('qa'),
('ai_developer'),
('ai_architect'),
('platform_admin'),
('auditor'),
('super_admin');

-- Modules
INSERT INTO modules (module_name) VALUES
('infra_hub'),
('ai_governance'),
('gen_bi'),
('gen_ai_studio'),
('verity'),
('agentic_ai'),
('ai_workbench'),
('data_studio');

-- UI View Permission Groups
INSERT INTO ui_view_permission_groups (group_name) VALUES
('aiservices_view'),
('architect_edit'),
('project'),
('admin'),
('business');

-- API Permission Groups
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

-- Role-Module Mappings
INSERT INTO role_module_access_mappings (role_id, module_id) VALUES
-- admin_verity
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM modules WHERE module_name='infra_hub')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM modules WHERE module_name='ai_governance')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM modules WHERE module_name='gen_bi')),
-- org_admin
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM modules WHERE module_name='gen_ai_studio')),
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM modules WHERE module_name='infra_hub')),
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM modules WHERE module_name='gen_bi')),
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM modules WHERE module_name='ai_governance')),
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM modules WHERE module_name='verity')),
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM modules WHERE module_name='agentic_ai')),
-- qa
((SELECT id FROM roles WHERE role_name='qa'), (SELECT id FROM modules WHERE module_name='gen_ai_studio')),
((SELECT id FROM roles WHERE role_name='qa'), (SELECT id FROM modules WHERE module_name='infra_hub')),
((SELECT id FROM roles WHERE role_name='qa'), (SELECT id FROM modules WHERE module_name='gen_bi')),
((SELECT id FROM roles WHERE role_name='qa'), (SELECT id FROM modules WHERE module_name='ai_governance')),
((SELECT id FROM roles WHERE role_name='qa'), (SELECT id FROM modules WHERE module_name='verity')),
((SELECT id FROM roles WHERE role_name='qa'), (SELECT id FROM modules WHERE module_name='agentic_ai')),
-- ai_developer
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM modules WHERE module_name='gen_ai_studio')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM modules WHERE module_name='infra_hub')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM modules WHERE module_name='gen_bi')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM modules WHERE module_name='ai_governance')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM modules WHERE module_name='verity')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM modules WHERE module_name='agentic_ai')),
-- ai_architect
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM modules WHERE module_name='gen_ai_studio')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM modules WHERE module_name='infra_hub')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM modules WHERE module_name='gen_bi')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM modules WHERE module_name='ai_governance')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM modules WHERE module_name='verity')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM modules WHERE module_name='agentic_ai')),
-- platform_admin
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM modules WHERE module_name='gen_ai_studio')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM modules WHERE module_name='infra_hub')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM modules WHERE module_name='gen_bi')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM modules WHERE module_name='ai_governance')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM modules WHERE module_name='ai_workbench')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM modules WHERE module_name='data_studio')),
-- auditor
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM modules WHERE module_name='infra_hub')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM modules WHERE module_name='gen_bi')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM modules WHERE module_name='ai_governance')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM modules WHERE module_name='verity')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM modules WHERE module_name='agentic_ai')),
-- super_admin
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM modules WHERE module_name='gen_bi')),
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM modules WHERE module_name='ai_workbench')),
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM modules WHERE module_name='data_studio')),
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM modules WHERE module_name='ai_governance'));

-- Role-UI View Permission Groups
INSERT INTO role_ui_view_permission_groups (role_id, group_id) VALUES
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM ui_view_permission_groups WHERE group_name='aiservices_view')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM ui_view_permission_groups WHERE group_name='architect_edit')),
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM ui_view_permission_groups WHERE group_name='aiservices_view')),
((SELECT id FROM roles WHERE role_name='qa'), (SELECT id FROM ui_view_permission_groups WHERE group_name='project')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM ui_view_permission_groups WHERE group_name='project')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM ui_view_permission_groups WHERE group_name='admin')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM ui_view_permission_groups WHERE group_name='architect_edit')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM ui_view_permission_groups WHERE group_name='business')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM ui_view_permission_groups WHERE group_name='admin')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM ui_view_permission_groups WHERE group_name='project')),
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM ui_view_permission_groups WHERE group_name='project')),
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM ui_view_permission_groups WHERE group_name='business')),
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM ui_view_permission_groups WHERE group_name='admin'));

-- Role-API Permission Groups
INSERT INTO role_api_permission_groups (role_id, group_id) VALUES
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM api_permission_groups_ref WHERE group_name='workspace_edit_verity')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM api_permission_groups_ref WHERE group_name='usermanagement_view')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM api_permission_groups_ref WHERE group_name='dashboard_view')),
((SELECT id FROM roles WHERE role_name='admin_verity'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_edit')),
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_view')),
((SELECT id FROM roles WHERE role_name='org_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_edit')),
((SELECT id FROM roles WHERE role_name='qa'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_view')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM api_permission_groups_ref WHERE group_name='workspace_view')),
((SELECT id FROM roles WHERE role_name='ai_developer'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_view')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_edit')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM api_permission_groups_ref WHERE group_name='workspace_view')),
((SELECT id FROM roles WHERE role_name='ai_architect'), (SELECT id FROM api_permission_groups_ref WHERE group_name='dashboard_view')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='project_edit')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='workspace_edit')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_edit')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='dashboard_view')),
((SELECT id FROM roles WHERE role_name='platform_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='dashboard_metrics_view')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM api_permission_groups_ref WHERE group_name='dashboard_view')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM api_permission_groups_ref WHERE group_name='workspace_view')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM api_permission_groups_ref WHERE group_name='dashboard_metrics_view')),
((SELECT id FROM roles WHERE role_name='auditor'), (SELECT id FROM api_permission_groups_ref WHERE group_name='projectmngt_view')),
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='workspace_edit')),
((SELECT id FROM roles WHERE role_name='super_admin'), (SELECT id FROM api_permission_groups_ref WHERE group_name='project_edit'));
