"""
Central editable portfolio data for Sujan Chaudhary.

Update your personal details, social URLs, project links, skills, and
achievements in this single file — no need to hunt through HTML templates.
Never invent URLs or credentials; leave unavailable links as None until ready.
"""

from __future__ import annotations

PROFILE = {
    'initials': 'SC',
    'full_name': 'Sujan Chaudhary',
    'greeting': "HELLO, I'M",
    'headline_tagline': 'Aspiring Developer. Creative Thinker. Technology Enthusiast.',
    'professional_title': 'Aspiring Software Developer | UI/UX Enthusiast | BSc CSIT Student',
    'hero_description': (
        "I'm a BSc CSIT student passionate about building modern web experiences, "
        'exploring technology, solving problems, and transforming creative ideas '
        'into meaningful digital solutions.'
    ),
    'roles': [
        'Aspiring Software Developer',
        'UI/UX Enthusiast',
        'Python Developer',
        'Web Development Enthusiast',
        'Technology Explorer',
    ],
    'location': 'Gongabu, Kathmandu, Nepal',
    'degree': 'BSc CSIT (Tribhuvan University)',
    'college': 'Asian School of Management and Technology (ASMT)',
    'availability_text': 'Open to internships & collaborations',
    'footer_tagline': (
        'Building clean, user-focused web experiences while continuously '
        'learning Python, Django, AI fundamentals, and modern UI/UX design.'
    ),
    # Editable optional portrait path inside static/, e.g. 'portfolio/images/sujan.jpg'.
    # When None, the hero displays the bespoke architectural CSS/SVG visual.
    'portrait_static_path': 'portfolio/images/sujan.jpg',
    # Contact & social links
    'email': 'suzzancdy26@gmail.com',
    'github_url': 'https://github.com/Suzzancdy26',
    'seo': {
        'title': 'Sujan Chaudhary — Aspiring Software Developer & UI/UX Enthusiast',
        'description': (
            'Personal developer portfolio of Sujan Chaudhary, a BSc CSIT student at '
            'Asian School of Management and Technology (Tribhuvan University), Kathmandu. '
            'Explore projects in Python, Django, Web Development, UI/UX Design, and AI Search Algorithms.'
        ),
        'keywords': (
            'Sujan Chaudhary, BSc CSIT, Tribhuvan University, ASMT, developer portfolio, '
            'Python, Django, UI/UX Design, HTML, CSS, JavaScript, Kathmandu, Nepal'
        ),
    },
}

ABOUT = {
    'eyebrow': 'About Me',
    'heading': 'Getting to Know Me',
    'paragraphs': [
        (
            "I'm Sujan Chaudhary, currently pursuing BSc CSIT at Tribhuvan University "
            'through Asian School of Management and Technology, Kathmandu.'
        ),
        (
            'I enjoy exploring technology, developing creative solutions, and learning '
            'how software works. My interests include web development, Python programming, '
            'artificial intelligence, and user interface design.'
        ),
        (
            'I believe in continuous learning, practical experimentation, and building '
            'projects that solve real-world problems.'
        ),
    ],
    'highlights': [
        {'label': 'Focus Areas', 'value': 'Web Dev, Python & UI/UX'},
        {'label': 'Current Study', 'value': 'BSc CSIT · TU'},
        {'label': 'Base', 'value': 'Kathmandu, Nepal'},
        {'label': 'Goal', 'value': 'Impactful Software Engineering'},
    ],
    'interests': [
        'Web Development',
        'UI/UX Design',
        'Python & Django',
        'AI Fundamentals',
        'Problem Solving',
        'Algorithms',
    ],
    'timeline': [
        {
            'tag': 'Previous Education',
            'title': 'Rehdon College',
            'subtitle': 'Samakhusi, Kathmandu',
            'description': 'Completed +2 higher secondary education.',
            'status': 'Completed',
            'accent': 'sage',
        },
        {
            'tag': 'Current Degree',
            'title': 'Asian School of Management and Technology',
            'subtitle': 'Gongabu, Kathmandu · Tribhuvan University',
            'description': 'Currently pursuing Bachelor of Science in Computer Science and Information Technology (BSc CSIT).',
            'status': 'In Progress',
            'accent': 'sage',
        },
        {
            'tag': 'Award',
            'title': 'Hackathon 2025',
            'subtitle': 'Best UI/UX Design Award',
            'description': 'Participated in the 2025 hackathon and earned recognition for Best UI/UX Design.',
            'status': 'Winner',
            'accent': 'pear',
        },
        {
            'tag': 'Training',
            'title': 'Tokha Municipality',
            'subtitle': 'Basic Artificial Intelligence Training',
            'description': 'Completed foundational AI training exploring core artificial intelligence concepts.',
            'status': 'Completed',
            'accent': 'sage',
        },
    ],
}

# Skill progress percentages are editable visual indicators representing
# honest student-level familiarity (never inflated to claim expert mastery).
SKILL_CATEGORIES = [
    {
        'id': 'frontend',
        'title': 'Frontend Development',
        'icon': 'layout',
        'subtitle': 'Building clean, responsive, accessible interfaces.',
        'skills': [
            {'name': 'HTML5', 'level_label': 'Strong Foundation', 'level_pct': 82},
            {'name': 'CSS3', 'level_label': 'Strong Foundation', 'level_pct': 80},
            {'name': 'JavaScript', 'level_label': 'Intermediate', 'level_pct': 65},
        ],
    },
    {
        'id': 'programming',
        'title': 'Programming',
        'icon': 'code',
        'subtitle': 'Writing readable logic and core applications.',
        'skills': [
            {'name': 'Python', 'level_label': 'Good Foundation', 'level_pct': 74},
        ],
    },
    {
        'id': 'frameworks',
        'title': 'Frameworks',
        'icon': 'layers',
        'subtitle': 'Exploring structured server-side web architecture.',
        'skills': [
            {'name': 'Django (Learning)', 'level_label': 'Learning', 'level_pct': 45},
        ],
    },
    {
        'id': 'cs',
        'title': 'Computer Science',
        'icon': 'cpu',
        'subtitle': 'Core analytical and algorithmic thinking.',
        'skills': [
            {'name': 'Data Structures & Algorithms', 'level_label': 'Basic', 'level_pct': 55},
            {'name': 'Breadth-First Search (BFS)', 'level_label': 'Fundamentals', 'level_pct': 62},
            {'name': 'Depth-First Search (DFS)', 'level_label': 'Fundamentals', 'level_pct': 62},
            {'name': 'Problem Solving', 'level_label': 'Developing', 'level_pct': 70},
        ],
    },
    {
        'id': 'design',
        'title': 'Design',
        'icon': 'palette',
        'subtitle': 'Crafting intuitive, thoughtful user experiences.',
        'skills': [
            {'name': 'UI/UX Design', 'level_label': 'Award-Recognized', 'level_pct': 78},
            {'name': 'Responsive Web Design', 'level_label': 'Strong Foundation', 'level_pct': 80},
            {'name': 'Interface Design', 'level_label': 'Good Foundation', 'level_pct': 75},
        ],
    },
]

# Leave live_url / github_url as None until you publish the repository or deployment.
PROJECTS = [
    {
        'slug': 'csit-planner-hub',
        'number': '01',
        'title': 'CSIT Planner Hub',
        'category': 'web',
        'category_label': 'Academic Productivity',
        'short_description': (
            'An academic productivity concept designed to help CSIT students organize '
            'their learning, manage study activities, and access useful academic resources.'
        ),
        'detailed_description': (
            'CSIT Planner Hub brings structure to semester coursework by helping BSc CSIT '
            'students plan study tasks, organize subject materials, and keep academic '
            'priorities in one clean interface. Built with a strong focus on usability '
            'and student-friendly visual hierarchy.'
        ),
        'highlights': [
            'Clean, distraction-free academic planning concept',
            'Focused on helping CSIT students organize study activities',
            'Responsive layout tailored for both desktop and mobile study sessions',
        ],
        'technologies': ['HTML', 'CSS', 'JavaScript', 'Python'],
        'visual_type': 'planner',
        'live_url': None,     # Add your deployed URL here when available
        'github_url': None,   # Add your GitHub repo URL here when available
    },
    {
        'slug': 'bank-management-system',
        'number': '02',
        'title': 'Bank Management System',
        'category': 'python',
        'category_label': 'Python Application',
        'short_description': (
            'A Python-based banking management application demonstrating fundamental '
            'banking operations and basic programming concepts.'
        ),
        'detailed_description': (
            'A structured Python project created to practice core software development '
            'principles through classic banking operations such as account workflows, '
            'input handling, and state management.'
        ),
        'highlights': [
            'Demonstrates fundamental banking operations in Python',
            'Applies structured control flow, functions, and clean logic',
            'Designed as a practical foundation for backend reasoning',
        ],
        'technologies': ['Python'],
        'visual_type': 'bank',
        'live_url': None,
        'github_url': None,
    },
    {
        'slug': 'python-calculator',
        'number': '03',
        'title': 'Python Calculator',
        'category': 'python',
        'category_label': 'Python Utility',
        'short_description': (
            'A simple calculator application developed to practice Python programming, '
            'mathematical operations, and logical implementation.'
        ),
        'detailed_description': (
            'A clean, focused Python calculator built to strengthen core programming '
            'fluency — handling arithmetic expressions, clear user interaction, and '
            'dependable validation logic.'
        ),
        'highlights': [
            'Implements essential arithmetic operations cleanly',
            'Practiced logical decomposition and edge-case thinking',
            'Lightweight, straightforward Python utility',
        ],
        'technologies': ['Python'],
        'visual_type': 'calculator',
        'live_url': None,
        'github_url': None,
    },
    {
        'slug': 'ai-search-algorithms',
        'number': '04',
        'title': 'AI Search Algorithms',
        'category': 'ai',
        'category_label': 'Artificial Intelligence',
        'short_description': (
            'An educational artificial intelligence project exploring Breadth-First Search '
            'and Depth-First Search algorithms for navigating search spaces.'
        ),
        'detailed_description': (
            'An algorithmic study implementing foundational uninformed search techniques — '
            'Breadth-First Search (BFS) and Depth-First Search (DFS) — to understand how '
            'traversal order, queues, stacks, and state exploration shape problem solving in AI.'
        ),
        'highlights': [
            'Hands-on implementation of Breadth-First Search (BFS)',
            'Hands-on implementation of Depth-First Search (DFS)',
            'Compares level-by-level vs. depth-first traversal strategies',
        ],
        'technologies': ['Python', 'Artificial Intelligence'],
        'visual_type': 'search',
        'live_url': None,
        'github_url': None,
    },
]

ACHIEVEMENTS = [
    {
        'id': 'best-uiux',
        'featured': True,
        'badge': 'Featured Award',
        'year': '2025',
        'title': 'Best UI/UX Design',
        'organization': 'Hackathon 2025',
        'description': (
            'Awarded Best UI/UX Design at the 2025 Hackathon for crafting a thoughtful, '
            'visually engaging, and user-centered interface experience under hackathon timelines.'
        ),
        'icon': 'award',
    },
    {
        'id': 'hackathon-participant',
        'featured': False,
        'badge': 'Competition',
        'year': '2025',
        'title': 'Hackathon Participant',
        'organization': 'Hackathon 2025',
        'description': (
            'Collaborated, prototyped, and pitched creative technical ideas alongside peers '
            'during the 2025 Hackathon experience.'
        ),
        'icon': 'zap',
    },
    {
        'id': 'ai-training',
        'featured': False,
        'badge': 'Training',
        'year': 'Completed',
        'title': 'Basic Artificial Intelligence Training',
        'organization': 'Tokha Municipality',
        'description': (
            'Completed foundational training in Artificial Intelligence organized by '
            'Tokha Municipality, building an early grasp of AI concepts and applications.'
        ),
        'icon': 'sparkles',
    },
]

# Factual highlight cards only — zero fabricated statistics.
FACTUAL_SNAPSHOT = [
    {'label': 'Current Degree', 'value': 'BSc CSIT', 'detail': 'Tribhuvan University'},
    {'label': 'Hackathon Recognition', 'value': 'Best UI/UX', 'detail': 'Hackathon 2025'},
    {'label': 'Community Training', 'value': 'AI Basics', 'detail': 'Tokha Municipality'},
    {'label': 'Showcased Works', 'value': '04', 'detail': 'Academic & Python Projects'},
]

EDUCATION = [
    {
        'period': 'Currently Studying',
        'status': 'In Progress',
        'is_current': True,
        'degree': 'Bachelor of Science in Computer Science and Information Technology (BSc CSIT)',
        'university': 'Tribhuvan University',
        'institution': 'Asian School of Management and Technology (ASMT)',
        'location': 'Gongabu, Kathmandu, Nepal',
        'description': (
            'Building strong academic foundations in programming, web technologies, '
            'data structures, algorithms, and artificial intelligence.'
        ),
    },
    {
        'period': 'Previous Education',
        'status': '+2 Completed',
        'is_current': False,
        'degree': 'Higher Secondary Education (+2)',
        'university': None,
        'institution': 'Rehdon College',
        'location': 'Samakhusi, Kathmandu, Nepal',
        'description': (
            'Completed +2 studies, establishing the academic foundation for pursuing '
            'computer science and software development.'
        ),
    },
]
