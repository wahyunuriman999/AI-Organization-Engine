</Agent System Instructions>
<==========================================>
# ==========================================
# AEGIS COGNITIVE RUNTIME PLATFORM
# PROPRIETARY AND CONFIDENTIAL
# Copyright (c) 2024-2026 Wahyu Nur Iman. 
# All rights reserved.
# ==========================================
from ..base_skill import SkillDefinition

ENGINEERING_SKILLS = [
    SkillDefinition(
        id='skill.engineering.python.core', name='Python Core', category='engineering.python',
        description='Core Python language skills, standard library, and paradigms.',
        capabilities_provided=['python_programming', 'scripting'], prerequisite_skills=[], common_roles=['Backend_Engineer', 'Fullstack_Engineer', 'Data_Engineer', 'ML_Engineer'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.python.fastapi', name='FastAPI', category='engineering.python',
        description='Building high-performance async APIs using FastAPI.',
        capabilities_provided=['api_development', 'async_python'], prerequisite_skills=['skill.engineering.python.core'], common_roles=['Backend_Engineer'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.js.core', name='JavaScript Core', category='engineering.javascript',
        description='Core JS/ES6+ language skills.',
        capabilities_provided=['js_programming'], prerequisite_skills=[], common_roles=['Frontend_Engineer', 'Fullstack_Engineer'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.js.react', name='React JS', category='engineering.javascript',
        description='Building UI components with React.',
        capabilities_provided=['ui_development', 'spa_development'], prerequisite_skills=['skill.engineering.js.core'], common_roles=['Frontend_Engineer', 'Fullstack_Engineer'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.infra.docker', name='Docker', category='engineering.infrastructure',
        description='Containerization using Docker.',
        capabilities_provided=['containerization'], prerequisite_skills=[], common_roles=['DevOps_Engineer', 'SRE', 'Backend_Engineer'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.infra.kubernetes', name='Kubernetes', category='engineering.infrastructure',
        description='Container orchestration with K8s.',
        capabilities_provided=['orchestration', 'cluster_management'], prerequisite_skills=['skill.engineering.infra.docker'], common_roles=['DevOps_Engineer', 'SRE'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.data.sql', name='SQL', category='engineering.data',
        description='Structured Query Language for RDBMS.',
        capabilities_provided=['data_querying', 'relational_db'], prerequisite_skills=[], common_roles=['Data_Engineer', 'Backend_Engineer', 'Database_Admin'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.mobile.react_native', name='React Native', category='engineering.mobile',
        description='Cross-platform mobile development with React Native.',
        capabilities_provided=['mobile_development_cross_platform'], prerequisite_skills=['skill.engineering.js.react'], common_roles=['Mobile_iOS_Engineer', 'Mobile_Android_Engineer'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.security.owasp', name='OWASP Security', category='engineering.security',
        description='Web application security best practices and OWASP top 10.',
        capabilities_provided=['secure_coding', 'vulnerability_assessment'], prerequisite_skills=[], common_roles=['Security_Engineer', 'Backend_Engineer', 'Frontend_Engineer'], domain='engineering'
    ),
    SkillDefinition(
        id='skill.engineering.general.git', name='Git Version Control', category='engineering.general',
        description='Source control management using Git.',
        capabilities_provided=['version_control', 'collaboration'], prerequisite_skills=[], common_roles=['Backend_Engineer', 'Frontend_Engineer', 'DevOps_Engineer', 'Fullstack_Engineer'], domain='engineering'
    ),
]\n