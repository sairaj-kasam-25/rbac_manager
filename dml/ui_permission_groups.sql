-- DML for ui_permission_groups

INSERT INTO ui_permission_groups (group_name, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
('pipeline_page_view', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
('aiservices_view', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
('aiservices_edit', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
('architect_edit', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
('aiservices_edit_undeploy', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');

-- Pages, Sections, Actions

INSERT INTO ui_permission_group_pages (group_id, page_name, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline2', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='aiservices_view'), 'aiservices', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='architect_edit'), 'architects', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='aiservices_edit_undeploy'), 'aiservices', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');


INSERT INTO ui_permission_group_sections (group_id, page_name, section_name, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline', 'pipeline_list', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline', 'pipeline_form', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline2', 'pipeline_list2', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline2', 'pipeline_form2', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='aiservices_view'), 'aiservices', 'ai_service', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='aiservices_view'), 'aiservices', 'ai_services_list', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='architect_edit'), 'architects', 'architect_list', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='architect_edit'), 'architects', 'architects', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='aiservices_edit_undeploy'), 'aiservices', 'ai_services_list', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');


INSERT INTO ui_permission_group_actions (group_id, page_name, section_name, action_name, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline', 'pipeline_list', 'view', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline', 'pipeline_form', 'test', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline2', 'pipeline_list2', 'create', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline2', 'pipeline_list2', 'delete', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline2', 'pipeline_list2', 'view', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline2', 'pipeline_form2', 'create', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='pipeline_page_view'), 'pipeline2', 'pipeline_form2', 'test', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='aiservices_view'), 'aiservices', 'ai_service', 'view', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='aiservices_view'), 'aiservices', 'ai_services_list', 'view_result', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='architect_edit'), 'architects', 'architect_list', 'view', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='architect_edit'), 'architects', 'architects', 'add', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='architect_edit'), 'architects', 'architects', 'deploy', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='architect_edit'), 'architects', 'architects', 'undeploy', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='architect_edit'), 'architects', 'architects', 'delete', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_permission_groups WHERE group_name='aiservices_edit_undeploy'), 'aiservices', 'ai_services_list', 'undeploy', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');