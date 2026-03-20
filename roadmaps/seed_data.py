"""
Seed dataset for initial gamified roadmaps.

This is intentionally small and curated so users can start immediately.
Unlock logic is handled by `roadmaps/views.py`:
  - Step unlocked by previous step completion (based on required resources)
  - Step completed when all required resources for that step are completed
"""

from urllib.parse import quote_plus


def yt_search(query: str, estimated_minutes: int = 120) -> dict:
    return {
        "resource_type": "youtube",
        "title": f"YouTube: {query}",
        "url": f"https://www.youtube.com/results?search_query={quote_plus(query)}",
        "estimated_minutes": estimated_minutes,
    }


SEED_ROLES = [
    {
        "name": "Junior Software Developer/Engineer",
        "slug": "junior-software-developer",
        "summary": "Write code, fix bugs, and build working features with a learning mindset.",
        "description": "You will learn core programming fundamentals, debugging practices, version control, and algorithmic thinking.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "Python fundamentals",
                "description": "Learn the basics of Python syntax and program flow.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Python Tutorial",
                        "url": "https://docs.python.org/3/tutorial/",
                        "estimated_minutes": 180,
                    },
                    yt_search("Python tutorial for beginners", 140),
                ],
                "course_recommendations": [
                    {
                        "platform": "coursera",
                        "title": "Python for Everybody",
                        "description": "University of Michigan's comprehensive Python course",
                        "url": "https://www.coursera.org/learn/python",
                        "difficulty_level": "Beginner",
                        "duration": "3 months",
                        "rating": 4.8,
                        "is_paid": False,
                        "instructor": "Charles Severance",
                        "order": 1
                    },
                    {
                        "platform": "udemy",
                        "title": "Complete Python Bootcamp",
                        "description": "From zero to hero in Python programming",
                        "url": "https://www.udemy.com/course/complete-python-bootcamp/",
                        "difficulty_level": "Beginner to Advanced",
                        "duration": "22 hours",
                        "rating": 4.6,
                        "is_paid": True,
                        "price": "$89.99",
                        "instructor": "Jose Portilla",
                        "order": 2
                    }
                ]
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "Git + everyday workflow",
                "description": "Learn branching/merging concepts and a practical Git workflow.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Atlassian Git Tutorials",
                        "url": "https://www.atlassian.com/git/tutorials",
                        "estimated_minutes": 120,
                    },
                    yt_search("git branching merging tutorial", 120),
                ],
                "course_recommendations": [
                    {
                        "platform": "udemy",
                        "title": "Git Complete Course",
                        "description": "Master Git and GitHub from scratch",
                        "url": "https://www.udemy.com/course/git-complete/",
                        "difficulty_level": "Beginner to Intermediate",
                        "duration": "8 hours",
                        "rating": 4.7,
                        "is_paid": True,
                        "price": "$74.99",
                        "instructor": "Jason Taylor",
                        "order": 1
                    },
                    {
                        "platform": "coursera",
                        "title": "Version Control with Git",
                        "description": "Learn Git workflows and best practices",
                        "url": "https://www.coursera.org/learn/git",
                        "difficulty_level": "Intermediate",
                        "duration": "1 month",
                        "rating": 4.5,
                        "is_paid": False,
                        "instructor": "Atlassian",
                        "order": 2
                    }
                ]
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Algorithms thinking",
                "description": "Build intuition for problem solving with data structures and algorithms.",
                "required_resources": [
                    {
                        "resource_type": "course",
                        "title": "MIT OCW: Introduction to Algorithms",
                        "url": "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/",
                        "estimated_minutes": 240,
                    },
                    yt_search("introduction to algorithms lecture", 200),
                ],
            },
        ],
    },
    {
        "name": "Web Developer",
        "slug": "web-developer",
        "summary": "Build websites and web apps (frontend, backend, or both).",
        "description": "You’ll learn the building blocks of the web, JavaScript interaction, and how browsers/web platforms work.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "HTML foundations",
                "description": "Learn semantic HTML and how pages are structured.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "MDN Learn: HTML",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn/HTML",
                        "estimated_minutes": 120,
                    },
                    yt_search("HTML basics semantic elements tutorial", 120),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "JavaScript for the web",
                "description": "Learn core JS and how it powers interactive web experiences.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "MDN Learn: JavaScript",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn/JavaScript",
                        "estimated_minutes": 160,
                    },
                    yt_search("JavaScript tutorial for beginners", 160),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Web APIs",
                "description": "Learn how the browser exposes features through Web APIs.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "MDN Learn: Client-side Web APIs",
                        "url": "https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs",
                        "estimated_minutes": 180,
                    },
                    yt_search("Web APIs Fetch API tutorial", 180),
                ],
            },
        ],
    },
    {
        "name": "Full Stack Developer",
        "slug": "full-stack-developer",
        "summary": "Work on both frontend and backend development end-to-end.",
        "description": "You’ll learn how to build backend features with Django, handle forms, and expose APIs with Django REST Framework.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "Django basics",
                "description": "Build your first Django app and understand request/response.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Django Tutorial (official docs)",
                        "url": "https://docs.djangoproject.com/en/stable/intro/tutorial01/",
                        "estimated_minutes": 160,
                    },
                    yt_search("Django tutorial for beginners", 150),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "Forms and validation",
                "description": "Learn how to collect and validate user input using Django forms.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Django Forms (official docs)",
                        "url": "https://docs.djangoproject.com/en/stable/topics/forms/",
                        "estimated_minutes": 140,
                    },
                    yt_search("Django forms validation tutorial", 120),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "APIs with DRF",
                "description": "Build REST endpoints and serialize data for frontends/mobile apps.",
                "required_resources": [
                    {
                        "resource_type": "course",
                        "title": "Django REST Framework Quickstart",
                        "url": "https://www.django-rest-framework.org/tutorial/quickstart/",
                        "estimated_minutes": 180,
                    },
                    yt_search("Django REST framework API tutorial", 170),
                ],
            },
        ],
    },
    {
        "name": "Data Analyst",
        "slug": "data-analyst",
        "summary": "Analyze datasets and turn data into decisions.",
        "description": "You’ll learn SQL fundamentals, use Python data tools, and interpret/communicate results.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "SQL foundations",
                "description": "Learn SELECT queries, filtering, joins, and aggregation.",
                "required_resources": [
                    {
                        "resource_type": "course",
                        "title": "Mode SQL Tutorial",
                        "url": "https://mode.com/sql-tutorial/",
                        "estimated_minutes": 160,
                    },
                    yt_search("SQL tutorial for beginners", 150),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "Pandas and data wrangling",
                "description": "Learn how to load, clean, and transform data with pandas.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Pandas Getting Started",
                        "url": "https://pandas.pydata.org/docs/getting_started/index.html",
                        "estimated_minutes": 180,
                    },
                    yt_search("pandas tutorial data cleaning", 170),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Data visualization with Python",
                "description": "Communicate insights using plots and charting best practices.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Matplotlib Tutorials",
                        "url": "https://matplotlib.org/stable/tutorials/index.html",
                        "estimated_minutes": 160,
                    },
                    yt_search("matplotlib data visualization tutorial", 160),
                ],
            },
        ],
    },
    {
        "name": "Cybersecurity Analyst",
        "slug": "cybersecurity-analyst",
        "summary": "Protect systems from security threats and investigate vulnerabilities.",
        "description": "You’ll learn common web/app risks, practice hands-on security basics, and understand cybersecurity frameworks.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "OWASP Top 10",
                "description": "Understand common security risks and how they show up in real apps.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "OWASP Top 10",
                        "url": "https://owasp.org/www-project-top-ten/",
                        "estimated_minutes": 90,
                    },
                    yt_search("OWASP Top 10 explained", 90),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "Hands-on security practice",
                "description": "Follow beginner paths and learn by doing (labs/challenges).",
                "required_resources": [
                    {
                        "resource_type": "course",
                        "title": "TryHackMe Paths",
                        "url": "https://tryhackme.com/paths",
                        "estimated_minutes": 240,
                    },
                    yt_search("TryHackMe beginner walkthroughs", 240),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Cybersecurity frameworks",
                "description": "Learn structured approaches for security governance and risk management.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "NIST Cybersecurity Framework",
                        "url": "https://www.nist.gov/cyberframework",
                        "estimated_minutes": 120,
                    },
                    yt_search("NIST cybersecurity framework overview", 120),
                ],
            },
        ],
    },
    {
        "name": "Game Developer",
        "slug": "game-developer",
        "summary": "Develop software specifically for gaming platforms.",
        "description": "You’ll learn core game development concepts, scripting, and how to build playable interactive experiences.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "Build your first 2D game",
                "description": "Learn the basic loop: scenes, nodes, input, and gameplay logic.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Godot: First 2D Game",
                        "url": "https://docs.godotengine.org/en/stable/getting_started/first_2d_game/index.html",
                        "estimated_minutes": 180,
                    },
                    yt_search("Godot first 2D game tutorial", 180),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "GDScript basics",
                "description": "Learn scripting fundamentals for game behavior.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Godot: GDScript Basics",
                        "url": "https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html",
                        "estimated_minutes": 160,
                    },
                    yt_search("GDScript basics tutorial", 160),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "First 3D game",
                "description": "Extend skills from 2D to 3D and learn core 3D patterns.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Godot: First 3D Game",
                        "url": "https://docs.godotengine.org/en/stable/tutorials/3d/your_first_3d_game/index.html",
                        "estimated_minutes": 200,
                    },
                    yt_search("Godot first 3D game tutorial", 200),
                ],
            },
        ],
    },
    {
        "name": "Technical Support/Support Engineer (L1/L2)",
        "slug": "technical-support-l1-l2",
        "summary": "Troubleshoot issues and help users resolve problems.",
        "description": "You’ll learn fundamentals of networking and OS basics, then build practical debugging/troubleshooting habits.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "HTTP status codes & web troubleshooting",
                "description": "Understand what common HTTP responses mean during real issues.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "MDN: HTTP Status Codes",
                        "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Status",
                        "estimated_minutes": 60,
                    },
                    yt_search("HTTP status codes tutorial", 60),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "Linux fundamentals",
                "description": "Learn the basics of navigating and using Linux systems.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Linux Journey",
                        "url": "https://linuxjourney.com/",
                        "estimated_minutes": 140,
                    },
                    yt_search("Linux command line tutorial beginner", 140),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Networking basics for support",
                "description": "Understand core networking concepts so you can explain fixes clearly.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Cisco Networking Basics",
                        "url": "https://www.cisco.com/site/us/en/learn/networking.html",
                        "estimated_minutes": 120,
                    },
                    yt_search("networking fundamentals tutorial for beginners", 120),
                ],
            },
        ],
    },
    {
        "name": "DevOps Engineer (Trainee)",
        "slug": "devops-engineer-trainee",
        "summary": "Automate workflows, manage deployments, and build reliable pipelines.",
        "description": "You’ll learn container basics, CI/CD workflows, and how orchestration works at a high level.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "Docker fundamentals",
                "description": "Understand containers and how to run apps consistently.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Docker: Get Started",
                        "url": "https://docs.docker.com/get-started/",
                        "estimated_minutes": 150,
                    },
                    yt_search("Docker tutorial for beginners", 150),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "GitHub Actions",
                "description": "Learn CI workflows to test/build/deploy automatically.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "GitHub Actions: Quickstart",
                        "url": "https://docs.github.com/en/actions/quickstart",
                        "estimated_minutes": 120,
                    },
                    yt_search("GitHub Actions tutorial CI CD", 120),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Kubernetes basics",
                "description": "Understand core concepts behind orchestration.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Kubernetes Basics (official docs)",
                        "url": "https://kubernetes.io/docs/tutorials/kubernetes-basics/",
                        "estimated_minutes": 200,
                    },
                    yt_search("Kubernetes basics tutorial", 200),
                ],
            },
        ],
    },
    {
        "name": "Database Administrator (Trainee)",
        "slug": "database-administrator-trainee",
        "summary": "Manage, secure, and maintain databases.",
        "description": "You’ll learn core database concepts, SQL practice, and how to think about reliability and backups.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "SQL essentials",
                "description": "Build confidence with SELECTs, filtering, joins, and grouping.",
                "required_resources": [
                    {
                        "resource_type": "course",
                        "title": "Mode SQL Tutorial",
                        "url": "https://mode.com/sql-tutorial/",
                        "estimated_minutes": 160,
                    },
                    yt_search("SQL tutorial for databases", 160),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "Indexing & query performance",
                "description": "Learn the basics of indexes and query plans at a conceptual level.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "PostgreSQL: Indexes",
                        "url": "https://www.postgresql.org/docs/current/indexes.html",
                        "estimated_minutes": 120,
                    },
                    yt_search("PostgreSQL indexing tutorial", 120),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Backup & recovery mindset",
                "description": "Understand backup strategies and recovery concepts.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "PostgreSQL: Backup and restore",
                        "url": "https://www.postgresql.org/docs/current/backup.html",
                        "estimated_minutes": 120,
                    },
                    yt_search("PostgreSQL backup and restore tutorial", 120),
                ],
            },
        ],
    },
    {
        "name": "Network/System Engineer (Trainee)",
        "slug": "network-system-engineer-trainee",
        "summary": "Work with networking infrastructure, servers, and security fundamentals.",
        "description": "You’ll learn core networking, practical OS knowledge, and secure remote access concepts.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "TCP/IP fundamentals",
                "description": "Learn how packets, sockets, and protocols relate in practice.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Beej: Guide to Network Programming",
                        "url": "https://beej.us/guide/bgnet/",
                        "estimated_minutes": 160,
                    },
                    yt_search("TCP IP networking tutorial", 160),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "Linux administration basics",
                "description": "Learn everyday server tasks and command-line fundamentals.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Linux Journey",
                        "url": "https://linuxjourney.com/",
                        "estimated_minutes": 140,
                    },
                    yt_search("Linux administration tutorial beginner", 140),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Secure SSH access",
                "description": "Understand how SSH works and common configuration options.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "OpenSSH Manual",
                        "url": "https://www.openssh.com/manual.html",
                        "estimated_minutes": 120,
                    },
                    yt_search("SSH tutorial security best practices", 120),
                ],
            },
        ],
    },
    {
        "name": "Automation Tester",
        "slug": "automation-tester",
        "summary": "Automate testing to improve reliability and speed.",
        "description": "You’ll learn browser automation basics, build tests with pytest, and practice modern end-to-end testing patterns.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "Selenium basics",
                "description": "Learn how to automate browsers and interact with web elements.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Selenium Documentation",
                        "url": "https://www.selenium.dev/documentation/",
                        "estimated_minutes": 140,
                    },
                    yt_search("Selenium automation tutorial", 140),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "pytest (test runner)",
                "description": "Learn how to write and run test suites with pytest.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "pytest: Getting Started",
                        "url": "https://docs.pytest.org/en/stable/getting-started.html",
                        "estimated_minutes": 100,
                    },
                    yt_search("pytest tutorial beginner", 100),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Playwright for E2E tests",
                "description": "Use a modern automation framework for end-to-end testing workflows.",
                "required_resources": [
                    {
                        "resource_type": "course",
                        "title": "Playwright: Intro",
                        "url": "https://playwright.dev/docs/intro",
                        "estimated_minutes": 120,
                    },
                    yt_search("Playwright end to end testing tutorial", 120),
                ],
            },
        ],
    },
    {
        "name": "UI/UX Designer",
        "slug": "ui-ux-designer",
        "summary": "Design the user interface and user experience.",
        "description": "You’ll learn essential design tooling, creative problem framing, and accessibility best practices.",
        "steps": [
            {
                "level": "Beginner",
                "order": 1,
                "title": "Figma fundamentals",
                "description": "Learn the basics of designing screens and components.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "Figma Learn",
                        "url": "https://help.figma.com/hc/en-us/sections/14219042676889-Figma-Learn",
                        "estimated_minutes": 120,
                    },
                    yt_search("Figma tutorial for beginners", 120),
                ],
            },
            {
                "level": "Intermediate",
                "order": 2,
                "title": "Design thinking",
                "description": "Practice a structured way to understand users and define problems.",
                "required_resources": [
                    {
                        "resource_type": "article",
                        "title": "Stanford d.school: Design Thinking (Bootleg)",
                        "url": "https://dschool.stanford.edu/resources/design-thinking-bootleg",
                        "estimated_minutes": 90,
                    },
                    yt_search("design thinking tutorial dschool", 90),
                ],
            },
            {
                "level": "Advanced",
                "order": 3,
                "title": "Accessibility (WCAG basics)",
                "description": "Learn accessibility fundamentals so designs work for everyone.",
                "required_resources": [
                    {
                        "resource_type": "docs",
                        "title": "W3C: Intro to Accessibility",
                        "url": "https://www.w3.org/WAI/intro-accessibility/",
                        "estimated_minutes": 120,
                    },
                    yt_search("WCAG accessibility tutorial basics", 120),
                ],
            },
        ],
    },
]

