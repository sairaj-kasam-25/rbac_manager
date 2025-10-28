-- DML for ui_routes

INSERT INTO ui_routes (page_name, display_name, route_name, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
('pipeline', 'Pipeline Management', '/project/pipeline/form', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
('pipeline2', 'Pipeline Management2', '/project/pipeline/form2', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
('aiservices', 'AI Services', 'apps/module/ai_services', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
('architects', 'AI Architects', 'apps/module/ai_architects', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');

-- Sections

INSERT INTO ui_route_sections (route_id, section_name, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
((SELECT id FROM ui_routes WHERE page_name='pipeline'), 'pipeline_list', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_routes WHERE page_name='pipeline'), 'pipeline_form', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_routes WHERE page_name='pipeline2'), 'pipeline_list2', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_routes WHERE page_name='pipeline2'), 'pipeline_form2', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_routes WHERE page_name='aiservices'), 'ai_service', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_routes WHERE page_name='aiservices'), 'ai_services_list', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_routes WHERE page_name='architects'), 'architect_list', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM ui_routes WHERE page_name='architects'), 'architects', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');

-- Actions

INSERT INTO ui_route_actions (section_id, action_name, condition, permission_group, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='pipeline' AND s.section_name='pipeline_list'), 'btncreate', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='pipeline' AND s.section_name='pipeline_form'), 'create', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='pipeline' AND s.section_name='pipeline_form'), 'test', '{"op": "in", "attr": "user.groups", "value": ["qa", "dev"]}', NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='pipeline2' AND s.section_name='pipeline_list2'), 'create', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='pipeline2' AND s.section_name='pipeline_list2'), 'delete', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='pipeline2' AND s.section_name='pipeline_list2'), 'view', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='pipeline2' AND s.section_name='pipeline_form2'), 'create', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='pipeline2' AND s.section_name='pipeline_form2'), 'test', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='aiservices' AND s.section_name='ai_service'), 'view', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='aiservices' AND s.section_name='ai_services_list'), 'add', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='aiservices' AND s.section_name='ai_services_list'), 'deploy', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='aiservices' AND s.section_name='ai_services_list'), 'undeploy', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='aiservices' AND s.section_name='ai_services_list'), 'delete', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='aiservices' AND s.section_name='ai_services_list'), 'restore', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='aiservices' AND s.section_name='ai_services_list'), 'test', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='aiservices' AND s.section_name='ai_services_list'), 'view_result', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='architects' AND s.section_name='architect_list'), 'view', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='architects' AND s.section_name='architects'), 'add', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='architects' AND s.section_name='architects'), 'deploy', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='architects' AND s.section_name='architects'), 'undeploy', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='architects' AND s.section_name='architects'), 'delete', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='architects' AND s.section_name='architects'), 'restore', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='architects' AND s.section_name='architects'), 'test', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT s.id FROM ui_route_sections s JOIN ui_routes r ON s.route_id = r.id WHERE r.page_name='architects' AND s.section_name='architects'), 'view_result', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');