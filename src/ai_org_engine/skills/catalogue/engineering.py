# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================

from ..base_skill import SkillDefinition

ENGINEERING_SKILLS = [
    # engineering.python (6)
    SkillDefinition(
        id='skill.engineering.python.core',
        name='Python Core',
        category='engineering.python',
        description='Core Python programming and advanced features',
        capabilities_provided=['python_programming', 'scripting', 'backend_development'],
        prerequisite_skills=[],
        common_roles=['Backend Engineer', 'Data Engineer', 'ML Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.python.fastapi',
        name='FastAPI',
        category='engineering.python',
        description='Building high-performance APIs with FastAPI',
        capabilities_provided=['api_development', 'web_framework', 'async_programming'],
        prerequisite_skills=['skill.engineering.python.core'],
        common_roles=['Backend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.python.django',
        name='Django',
        category='engineering.python',
        description='Full-stack web development with Django',
        capabilities_provided=['web_framework', 'full_stack_development', 'mvc_architecture'],
        prerequisite_skills=['skill.engineering.python.core'],
        common_roles=['Backend Engineer', 'Full Stack Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.python.flask',
        name='Flask',
        category='engineering.python',
        description='Microframework web development with Flask',
        capabilities_provided=['web_framework', 'microservices_architecture', 'api_development'],
        prerequisite_skills=['skill.engineering.python.core'],
        common_roles=['Backend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.python.sqlalchemy',
        name='SQLAlchemy',
        category='engineering.python',
        description='Database interaction using SQLAlchemy ORM',
        capabilities_provided=['orm_management', 'database_integration', 'sql_querying'],
        prerequisite_skills=['skill.engineering.python.core'],
        common_roles=['Backend Engineer', 'Data Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.python.pydantic',
        name='Pydantic',
        category='engineering.python',
        description='Data validation and settings management using python type annotations',
        capabilities_provided=['data_validation', 'schema_definition', 'type_checking'],
        prerequisite_skills=['skill.engineering.python.core'],
        common_roles=['Backend Engineer', 'ML Engineer'],
        domain='engineering'
    ),

    # engineering.javascript (6)
    SkillDefinition(
        id='skill.engineering.javascript.core',
        name='JavaScript Core',
        category='engineering.javascript',
        description='Core JavaScript language and modern ES features',
        capabilities_provided=['js_programming', 'frontend_development', 'scripting'],
        prerequisite_skills=[],
        common_roles=['Frontend Engineer', 'Full Stack Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.javascript.typescript',
        name='TypeScript',
        category='engineering.javascript',
        description='Typed superset of JavaScript for scalable applications',
        capabilities_provided=['typescript_development', 'static_typing', 'frontend_development'],
        prerequisite_skills=['skill.engineering.javascript.core'],
        common_roles=['Frontend Engineer', 'Full Stack Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.javascript.react',
        name='React',
        category='engineering.javascript',
        description='Building user interfaces with React',
        capabilities_provided=['spa_development', 'component_architecture', 'ui_development'],
        prerequisite_skills=['skill.engineering.javascript.core'],
        common_roles=['Frontend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.javascript.nextjs',
        name='Next.js',
        category='engineering.javascript',
        description='React framework for production grade applications',
        capabilities_provided=['ssr_development', 'full_stack_development', 'spa_development'],
        prerequisite_skills=['skill.engineering.javascript.react'],
        common_roles=['Frontend Engineer', 'Full Stack Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.javascript.nodejs',
        name='Node.js',
        category='engineering.javascript',
        description='Server-side JavaScript runtime environment',
        capabilities_provided=['backend_development', 'api_development', 'server_side_js'],
        prerequisite_skills=['skill.engineering.javascript.core'],
        common_roles=['Backend Engineer', 'Full Stack Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.javascript.vuejs',
        name='Vue.js',
        category='engineering.javascript',
        description='Progressive JavaScript framework for building UIs',
        capabilities_provided=['spa_development', 'ui_development', 'component_architecture'],
        prerequisite_skills=['skill.engineering.javascript.core'],
        common_roles=['Frontend Engineer'],
        domain='engineering'
    ),

    # engineering.infrastructure (7)
    SkillDefinition(
        id='skill.engineering.infrastructure.docker',
        name='Docker',
        category='engineering.infrastructure',
        description='Containerization of applications using Docker',
        capabilities_provided=['containerization', 'environment_consistency', 'deployment'],
        prerequisite_skills=[],
        common_roles=['DevOps Engineer', 'Backend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.infrastructure.kubernetes',
        name='Kubernetes',
        category='engineering.infrastructure',
        description='Container orchestration and scaling with Kubernetes',
        capabilities_provided=['orchestration', 'cluster_management', 'scaling'],
        prerequisite_skills=['skill.engineering.infrastructure.docker'],
        common_roles=['DevOps Engineer', 'Platform Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.infrastructure.terraform',
        name='Terraform',
        category='engineering.infrastructure',
        description='Infrastructure as Code (IaC) using Terraform',
        capabilities_provided=['iac_management', 'infrastructure_provisioning', 'automation'],
        prerequisite_skills=[],
        common_roles=['DevOps Engineer', 'Platform Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.infrastructure.aws',
        name='AWS',
        category='engineering.infrastructure',
        description='Amazon Web Services cloud computing platform',
        capabilities_provided=['cloud_aws', 'cloud_architecture', 'infrastructure_management'],
        prerequisite_skills=[],
        common_roles=['Cloud Engineer', 'DevOps Engineer', 'Backend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.infrastructure.gcp',
        name='GCP',
        category='engineering.infrastructure',
        description='Google Cloud Platform services and infrastructure',
        capabilities_provided=['cloud_gcp', 'cloud_architecture', 'infrastructure_management'],
        prerequisite_skills=[],
        common_roles=['Cloud Engineer', 'DevOps Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.infrastructure.azure',
        name='Azure',
        category='engineering.infrastructure',
        description='Microsoft Azure cloud computing platform',
        capabilities_provided=['cloud_azure', 'cloud_architecture', 'infrastructure_management'],
        prerequisite_skills=[],
        common_roles=['Cloud Engineer', 'DevOps Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.infrastructure.cicd',
        name='CI/CD Pipelines',
        category='engineering.infrastructure',
        description='Continuous Integration and Continuous Deployment automation',
        capabilities_provided=['ci_cd', 'release_automation', 'pipeline_management'],
        prerequisite_skills=[],
        common_roles=['DevOps Engineer', 'Release Engineer'],
        domain='engineering'
    ),

    # engineering.data (5)
    SkillDefinition(
        id='skill.engineering.data.sql',
        name='SQL',
        category='engineering.data',
        description='Structured Query Language for database management',
        capabilities_provided=['data_querying', 'relational_db', 'data_analysis'],
        prerequisite_skills=[],
        common_roles=['Data Engineer', 'Backend Engineer', 'Data Analyst'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.data.postgresql',
        name='PostgreSQL',
        category='engineering.data',
        description='Advanced open-source relational database',
        capabilities_provided=['relational_db', 'database_administration', 'performance_tuning'],
        prerequisite_skills=['skill.engineering.data.sql'],
        common_roles=['Database Administrator', 'Backend Engineer', 'Data Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.data.mongodb',
        name='MongoDB',
        category='engineering.data',
        description='Document-oriented NoSQL database program',
        capabilities_provided=['nosql_db', 'document_database', 'data_modeling'],
        prerequisite_skills=[],
        common_roles=['Backend Engineer', 'Data Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.data.redis',
        name='Redis',
        category='engineering.data',
        description='In-memory data structure store used as database, cache, and message broker',
        capabilities_provided=['caching', 'in_memory_db', 'performance_optimization'],
        prerequisite_skills=[],
        common_roles=['Backend Engineer', 'DevOps Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.data.modeling',
        name='Data Modeling',
        category='engineering.data',
        description='Process of creating a data model for an information system',
        capabilities_provided=['data_modeling', 'schema_design', 'database_architecture'],
        prerequisite_skills=['skill.engineering.data.sql'],
        common_roles=['Data Architect', 'Data Engineer'],
        domain='engineering'
    ),

    # engineering.architecture (5)
    SkillDefinition(
        id='skill.engineering.architecture.system_design',
        name='System Design',
        category='engineering.architecture',
        description='Designing complex, scalable, and reliable software systems',
        capabilities_provided=['system_design', 'architecture_planning', 'scalability_design'],
        prerequisite_skills=[],
        common_roles=['Software Architect', 'Staff Engineer', 'Senior Backend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.architecture.microservices',
        name='Microservices',
        category='engineering.architecture',
        description='Architectural style that structures an application as a collection of services',
        capabilities_provided=['microservices_architecture', 'distributed_systems', 'service_design'],
        prerequisite_skills=['skill.engineering.architecture.system_design'],
        common_roles=['Software Architect', 'Backend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.architecture.event_driven',
        name='Event-Driven Architecture',
        category='engineering.architecture',
        description='Software architecture paradigm promoting the production, detection, consumption of events',
        capabilities_provided=['event_driven_design', 'asynchronous_architecture', 'message_queues'],
        prerequisite_skills=['skill.engineering.architecture.system_design'],
        common_roles=['Software Architect', 'Backend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.architecture.api_design',
        name='API Design (REST/GraphQL)',
        category='engineering.architecture',
        description='Designing robust and developer-friendly APIs',
        capabilities_provided=['api_design', 'rest_architecture', 'graphql_design'],
        prerequisite_skills=[],
        common_roles=['Backend Engineer', 'Software Architect'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.architecture.ddd',
        name='Domain-Driven Design',
        category='engineering.architecture',
        description='Software development approach focusing on complex domain models',
        capabilities_provided=['ddd', 'domain_modeling', 'strategic_design'],
        prerequisite_skills=['skill.engineering.architecture.system_design'],
        common_roles=['Software Architect', 'Staff Engineer'],
        domain='engineering'
    ),

    # engineering.testing (4)
    SkillDefinition(
        id='skill.engineering.testing.unit',
        name='Unit Testing',
        category='engineering.testing',
        description='Testing individual units or components of software',
        capabilities_provided=['unit_testing', 'test_automation', 'quality_assurance'],
        prerequisite_skills=[],
        common_roles=['Software Engineer', 'QA Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.testing.integration',
        name='Integration Testing',
        category='engineering.testing',
        description='Testing combined parts of an application to determine if they function correctly together',
        capabilities_provided=['integration_testing', 'system_testing', 'test_automation'],
        prerequisite_skills=['skill.engineering.testing.unit'],
        common_roles=['Software Engineer', 'QA Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.testing.e2e',
        name='E2E Testing',
        category='engineering.testing',
        description='End-to-End testing of the complete software application',
        capabilities_provided=['e2e_testing', 'ui_automation', 'acceptance_testing'],
        prerequisite_skills=['skill.engineering.testing.integration'],
        common_roles=['QA Engineer', 'SDET'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.testing.tdd',
        name='TDD',
        category='engineering.testing',
        description='Test-Driven Development methodology',
        capabilities_provided=['tdd', 'test_first_design', 'agile_practices'],
        prerequisite_skills=['skill.engineering.testing.unit'],
        common_roles=['Software Engineer'],
        domain='engineering'
    ),

    # engineering.mobile (3)
    SkillDefinition(
        id='skill.engineering.mobile.react_native',
        name='React Native',
        category='engineering.mobile',
        description='Cross-platform mobile app development with React Native',
        capabilities_provided=['mobile_cross_platform', 'mobile_development', 'js_programming'],
        prerequisite_skills=['skill.engineering.javascript.react'],
        common_roles=['Mobile Engineer', 'Frontend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.mobile.ios',
        name='iOS/Swift',
        category='engineering.mobile',
        description='Native iOS application development using Swift',
        capabilities_provided=['mobile_ios', 'swift_programming', 'native_mobile_development'],
        prerequisite_skills=[],
        common_roles=['iOS Engineer', 'Mobile Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.mobile.android',
        name='Android/Kotlin',
        category='engineering.mobile',
        description='Native Android application development using Kotlin',
        capabilities_provided=['mobile_android', 'kotlin_programming', 'native_mobile_development'],
        prerequisite_skills=[],
        common_roles=['Android Engineer', 'Mobile Engineer'],
        domain='engineering'
    ),

    # engineering.security (4)
    SkillDefinition(
        id='skill.engineering.security.owasp',
        name='OWASP Security',
        category='engineering.security',
        description='Understanding and mitigating OWASP Top 10 vulnerabilities',
        capabilities_provided=['secure_coding', 'vulnerability_mitigation', 'app_security'],
        prerequisite_skills=[],
        common_roles=['Security Engineer', 'Backend Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.security.crypto',
        name='Cryptography',
        category='engineering.security',
        description='Applied cryptography for securing data and communications',
        capabilities_provided=['cryptography', 'data_encryption', 'secure_communications'],
        prerequisite_skills=[],
        common_roles=['Security Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.security.auth',
        name='Auth Systems (OAuth2/JWT)',
        category='engineering.security',
        description='Implementing secure authentication and authorization systems',
        capabilities_provided=['auth_implementation', 'iam', 'identity_management'],
        prerequisite_skills=[],
        common_roles=['Backend Engineer', 'Security Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.security.sdlc',
        name='Secure SDLC',
        category='engineering.security',
        description='Integrating security practices into the software development lifecycle',
        capabilities_provided=['secure_sdlc', 'devsecops', 'threat_modeling'],
        prerequisite_skills=['skill.engineering.security.owasp'],
        common_roles=['Security Engineer', 'DevSecOps Engineer'],
        domain='engineering'
    ),

    # engineering.general (5)
    SkillDefinition(
        id='skill.engineering.general.git',
        name='Git',
        category='engineering.general',
        description='Distributed version control system for tracking changes',
        capabilities_provided=['version_control', 'collaboration', 'source_code_management'],
        prerequisite_skills=[],
        common_roles=['Software Engineer', 'DevOps Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.general.code_review',
        name='Code Review',
        category='engineering.general',
        description='Evaluating code to ensure quality, security, and maintainability',
        capabilities_provided=['code_review', 'quality_assurance', 'mentoring'],
        prerequisite_skills=[],
        common_roles=['Senior Engineer', 'Tech Lead'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.general.documentation',
        name='Documentation',
        category='engineering.general',
        description='Creating clear and comprehensive technical documentation',
        capabilities_provided=['technical_documentation', 'technical_writing', 'knowledge_sharing'],
        prerequisite_skills=[],
        common_roles=['Software Engineer', 'Technical Writer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.general.performance',
        name='Performance Optimization',
        category='engineering.general',
        description='Analyzing and improving software performance and efficiency',
        capabilities_provided=['performance_tuning', 'profiling', 'optimization'],
        prerequisite_skills=[],
        common_roles=['Software Engineer', 'Performance Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.general.debugging',
        name='Debugging',
        category='engineering.general',
        description='Identifying and resolving defects in software applications',
        capabilities_provided=['debugging', 'troubleshooting', 'issue_resolution'],
        prerequisite_skills=[],
        common_roles=['Software Engineer'],
        domain='engineering'
    ),

    # engineering.ml (5)
    SkillDefinition(
        id='skill.engineering.ml.core',
        name='Machine Learning',
        category='engineering.ml',
        description='Core machine learning algorithms and principles',
        capabilities_provided=['machine_learning', 'model_training', 'predictive_modeling'],
        prerequisite_skills=['skill.engineering.python.core'],
        common_roles=['ML Engineer', 'Data Scientist'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.ml.deep_learning',
        name='Deep Learning',
        category='engineering.ml',
        description='Neural networks and deep learning architectures',
        capabilities_provided=['deep_learning', 'neural_networks', 'ai_modeling'],
        prerequisite_skills=['skill.engineering.ml.core'],
        common_roles=['ML Engineer', 'AI Researcher'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.ml.nlp',
        name='NLP',
        category='engineering.ml',
        description='Natural Language Processing and text analysis',
        capabilities_provided=['nlp', 'text_processing', 'language_models'],
        prerequisite_skills=['skill.engineering.ml.deep_learning'],
        common_roles=['ML Engineer', 'NLP Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.ml.mlops',
        name='MLOps',
        category='engineering.ml',
        description='Machine Learning Operations for deploying and maintaining models',
        capabilities_provided=['mlops', 'model_deployment', 'pipeline_automation'],
        prerequisite_skills=['skill.engineering.ml.core', 'skill.engineering.infrastructure.docker'],
        common_roles=['MLOps Engineer', 'ML Engineer'],
        domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.ml.data_science',
        name='Data Science',
        category='engineering.ml',
        description='Extracting insights and knowledge from data',
        capabilities_provided=['data_science', 'statistical_analysis', 'data_visualization'],
        prerequisite_skills=['skill.engineering.python.core', 'skill.engineering.data.sql'],
        common_roles=['Data Scientist', 'Data Analyst'],
        domain='engineering'
    )
]
