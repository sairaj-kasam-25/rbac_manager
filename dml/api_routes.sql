-- DML for api_routes

INSERT INTO api_projects (api_projectid, display_name, description, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
('paas-be', 'PaaS Backend', 'Platform as a Service Backend', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
('infra-be', 'Infra Backend', 'Infrastructure Backend', 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');

-- Example for 'paas-be' project (partial, expand as needed)
INSERT INTO api_routes (project_id, route_key, path, method, match_type, condition, route_display_name, route_description, condition_display_name, condition_description, created_by, created_date, updated_by, updated_date, is_active, is_delete) VALUES
((SELECT id FROM api_projects WHERE api_projectid='paas-be'), 'aiservice_action_view2', 'aiservice/action/view', NULL, 'exact', NULL, 'AI Service Action View 2', 'Route for viewing AI service action 2', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM api_projects WHERE api_projectid='paas-be'), 'aiservice_action_view', 'aiservice/action/view', 'POST', 'exact', NULL, 'AI Service Action View', 'Route for viewing AI service action', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM api_projects WHERE api_projectid='paas-be'), 'aiservice_ai_service_logs', 'aiservice/ai-service-logs', NULL, 'exact', NULL, 'AI Service Logs', 'Route for AI service logs', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM api_projects WHERE api_projectid='paas-be'), 'aiservice_aiservicealert_logs', 'aiservice/aiservicealert/logs', NULL, 'exact', NULL, 'AI Service Alert Logs', 'Route for AI service alert logs', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N'),
((SELECT id FROM api_projects WHERE api_projectid='paas-be'), 'aiservice_consolelogs', 'aiservice/consolelogs', NULL, 'exact', NULL, 'AI Service Console Logs', 'Route for AI service console logs', NULL, NULL, 'system', CURRENT_TIMESTAMP, 'system', CURRENT_TIMESTAMP, 'Y', 'N');
-- Add all other routes as needed
-- Add all other routes as needed