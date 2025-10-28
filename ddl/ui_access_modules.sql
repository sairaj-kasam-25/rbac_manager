-- DDL for ui_access_modules

CREATE TABLE ui_access_modules (
    id SERIAL PRIMARY KEY,
    app_name VARCHAR(100) UNIQUE NOT NULL,
    app_title VARCHAR(100) NOT NULL,
    created_by VARCHAR(100),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active CHAR(1) DEFAULT 'Y',
    is_delete CHAR(1) DEFAULT 'N'
);

-- DML for ui_access_modules
INSERT INTO ui_access_modules (app_name, app_title) VALUES
('data_studio', 'Data Studio'),
('ai_workbench', 'AI Workbench'),
('gen_ai_studio', 'Gen AI Studio'),
('infra_hub', 'Infra Hub'),
('gen_bi', 'Gen BI'),
('ai_governance', 'AI Governance'),
('verity', 'Verity'),
('agentic_ai', 'Agentic AI');