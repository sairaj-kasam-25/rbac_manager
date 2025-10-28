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