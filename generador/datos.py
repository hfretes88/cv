"""Contenido del CV v2 en español e inglés."""

CONTACTO = {
    "ciudad": {"es": "Buenos Aires, Argentina", "en": "Buenos Aires, Argentina"},
    "tel": "+54 9 11 6215 5504",
    "mail": "hector.fretes@live.com.ar",
    "linkedin": "linkedin.com/in/hfretes88",
    "dispo": {"es": "Full-time · remoto o híbrido", "en": "Full-time · remote or hybrid · GMT-3"},
}
DISPO = {"es": "Disponibilidad", "en": "Availability"}

NOMBRE = "Héctor Esteban Fretes"

T = {
    "es": {
        "titulo": "Senior Full-Stack Developer · Java · React · React Native",
        "contacto": "Contacto",
        "perfil": "Perfil profesional",
        "experiencia": "Experiencia profesional",
        "anterior": "Experiencia anterior (2007 – 2015)",
        "proyecto": "Proyectos personales",
        "habilidades": "Habilidades",
        "educacion": "Educación",
        "cursos": "Cursos (Udemy)",
        "idiomas": "Idiomas",
        "tecnologias": "Tecnologías",
        "parttime": "Part-time",
        "texto_perfil": (
            "Desarrollador Full-Stack Senior con 19 años de experiencia construyendo "
            "aplicaciones web y móviles para banca, finanzas y e-commerce. Backend en "
            "Java y Spring con microservicios y APIs REST; frontend con React y Angular; "
            "apps móviles con React Native. Lideré el desarrollo de la app de Banca Móvil "
            "de Banco Patagonia y desarrollé la app de Banca Empresas de Banco Comafi. "
            "Uso IA (Claude Code, GitHub Copilot) en todo el ciclo de desarrollo: código, "
            "pruebas, revisión y documentación."
        ),
    },
    "en": {
        "titulo": "Senior Full-Stack Developer · Java · React · React Native",
        "contacto": "Contact",
        "perfil": "Professional profile",
        "experiencia": "Professional experience",
        "anterior": "Earlier experience (2007 – 2015)",
        "proyecto": "Personal projects",
        "habilidades": "Skills",
        "educacion": "Education",
        "cursos": "Courses (Udemy)",
        "idiomas": "Languages",
        "tecnologias": "Technologies",
        "parttime": "Part-time",
        "texto_perfil": (
            "Senior Full-Stack Developer with 19 years' experience building web and "
            "mobile applications for banking, finance and e-commerce. Backend in Java "
            "and Spring with microservices and REST APIs; frontend with React and "
            "Angular; mobile apps with React Native. Led development of Banco "
            "Patagonia's mobile banking app and built Banco Comafi's corporate banking "
            "app. I use AI (Claude Code, GitHub Copilot) across the whole development "
            "cycle: code, tests, review and documentation."
        ),
    },
}

# fechas: (inicio, fin) como (mes, año); fin None = actualidad
MESES = {
    "es": ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
}
ACTUAL = {"es": "Actualidad", "en": "Present"}

TRABAJOS = [
    {
        "empresa": {"es": "Freelance", "en": "Freelance"},
        "parttime": True,
        "puesto": "Full-Stack Developer",
        "desde": (9, 2025), "hasta": None,
        "stack": "Java · Node.js · TypeScript · Angular · React · Azure",
        "puntos": {
            "es": [
                "Desarrollo y consultoría Full-Stack con Java y Node.js/TypeScript para proyectos web y backend, con microservicios sobre PostgreSQL y MongoDB.",
                "Diseño e implemento soluciones en la nube con Azure.",
                "Desarrollo interfaces con Angular y React, y aplicaciones móviles con React Native.",
            ],
            "en": [
                "Full-stack development and consultancy with Java and Node.js/TypeScript for web and backend projects, using microservices on PostgreSQL and MongoDB.",
                "Design and implement cloud solutions on Azure.",
                "Build user interfaces with Angular and React, and mobile apps with React Native.",
            ],
        },
    },
    {
        "empresa": {"es": "Banco Comafi (vía Boreal-IT)", "en": "Banco Comafi (via Boreal-IT)"},
        "puesto": "Full-Stack Developer",
        "desde": (11, 2025), "hasta": (6, 2026),
        "stack": "React Native · Java · Spring · SQL Server",
        "puntos": {
            "es": [
                "Desarrollé y evolucioné la app móvil de Banca Empresas con React Native, integrada con los servicios del banco.",
                "Desarrollé y publiqué APIs RESTful con Spring en una arquitectura de microservicios sobre SQL Server.",
                "Aceleré el desarrollo y la revisión de código con GitHub Copilot y Claude, incluidas pruebas unitarias y documentación técnica.",
                "Trabajé en un equipo ágil con Scrum.",
            ],
            "en": [
                "Built and evolved the corporate banking mobile app with React Native, integrated with the bank's services.",
                "Developed and published RESTful APIs with Spring in a microservices architecture on SQL Server.",
                "Sped up development and code review with GitHub Copilot and Claude, including unit tests and technical documentation.",
                "Worked in an agile Scrum team.",
            ],
        },
    },
    {
        "empresa": {"es": "Gire S.A.", "en": "Gire S.A."},
        "puesto": "Full-Stack Developer",
        "desde": (3, 2024), "hasta": (8, 2025),
        "stack": "Java · React · Angular · PHP · Azure",
        "puntos": {
            "es": [
                "Desarrollé y mantuve aplicaciones web con React y Angular.",
                "Diseñé e implementé APIs RESTful en Java sobre microservicios, con PostgreSQL, MySQL y SQL Server.",
                "Participé en el análisis de requisitos y en el despliegue automatizado con CI/CD.",
            ],
            "en": [
                "Developed and maintained web applications with React and Angular.",
                "Designed and implemented RESTful APIs in Java on microservices, with PostgreSQL, MySQL and SQL Server.",
                "Took part in requirements analysis and automated deployment through CI/CD.",
            ],
        },
    },
    {
        "empresa": {"es": "amiPass, Chile (Freelance)", "en": "amiPass, Chile (Freelance)"},
        "parttime": True,
        "puesto": "Full-Stack Developer",
        "desde": (10, 2020), "hasta": (3, 2024),
        "stack": "React Native · React · Java · TypeScript · Azure",
        "puntos": {
            "es": [
                "Desarrollé y mantuve las apps móviles multiplataforma de una plataforma de e-commerce con React Native.",
                "Desarrollé y di soporte a aplicaciones web con React.",
                "Desarrollé el backend en Java con microservicios, sobre PostgreSQL, MySQL y SQL Server.",
            ],
            "en": [
                "Built and maintained the cross-platform mobile apps of an e-commerce platform with React Native.",
                "Developed and supported web applications with React.",
                "Built the Java backend with microservices, on PostgreSQL, MySQL and SQL Server.",
            ],
        },
    },
    {
        "empresa": {"es": "IBM (consultor para HSBC Argentina)", "en": "IBM (consultant for HSBC Argentina)"},
        "puesto": "Full-Stack Developer",
        "desde": (11, 2022), "hasta": (1, 2024),
        "stack": "Java · JavaScript · PHP",
        "puntos": {
            "es": [
                "Mejoré y mantuve las aplicaciones CRM bancarias de HSBC Argentina.",
                "Desarrollo Full-Stack con backend en Java y frontend en JavaScript, en una arquitectura de microservicios.",
            ],
            "en": [
                "Improved and maintained HSBC Argentina's banking CRM applications.",
                "Full-stack development with a Java backend and JavaScript frontend, in a microservices architecture.",
            ],
        },
    },
    {
        "empresa": {"es": "Banco Patagonia S.A.", "en": "Banco Patagonia S.A."},
        "puesto": "Mobile & Java Developer",
        "desde": (11, 2019), "hasta": (11, 2022),
        "stack": "React Native · Android · iOS · Java · Oracle",
        "puntos": {
            "es": [
                "Lideré el desarrollo y mantenimiento de la app de Banca Móvil en un equipo ágil con Scrum.",
                "Desarrollé para Android, iOS y React Native, con servicios en Java sobre Oracle y SQL Server.",
            ],
            "en": [
                "Led development and maintenance of the mobile banking app in an agile Scrum team.",
                "Developed for Android, iOS and React Native, with Java services on Oracle and SQL Server.",
            ],
        },
    },
    {
        "empresa": {"es": "Besysoft S.A.", "en": "Besysoft S.A."},
        "puesto": "BPM / Java Developer",
        "desde": (10, 2015), "hasta": (11, 2019),
        "stack": "Oracle BPM 10.3 · BEA AquaLogic BPM 5.7 · Java",
        "puntos": {
            "es": [
                "Desarrollé y mantuve sistemas BPM para Banco San Juan, Nuevo Banco de Entre Ríos y Banco Hipotecario.",
            ],
            "en": [
                "Developed and maintained BPM systems for Banco San Juan, Nuevo Banco de Entre Ríos and Banco Hipotecario.",
            ],
        },
    },
]

ANTERIORES = [
    # (puesto, empresa es, empresa en, años, stack)
    ("Java Developer", "Galeno (vía Epidata)", "Galeno (via Epidata)", "2015", "Vaadin, Spring, Hibernate"),
    ("Java Developer", "PSA Peugeot Citroën (vía Experis)", "PSA Peugeot Citroën (via Experis)", "2014 – 2015", "Spring, Oracle, PL/SQL"),
    ("Java Developer", "Edenor (vía Tecnosoftware)", "Edenor (via Tecnosoftware)", "2012 – 2014", "Spring, Struts, Hibernate, Oracle"),
    ("Java Developer", "Tematika (vía ALT Consultores)", "Tematika (via ALT Consultores)", "2011 – 2012", "Spring, Struts, PHP"),
    ("C/C++ Programmer", "Telecom Personal (vía Atos)", "Telecom Personal (via Atos)", "2011", "Pro*C, PL/SQL, UNIX"),
    ("Java Developer", "Ternium Siderar (vía Tecnosoftware)", "Ternium Siderar (via Tecnosoftware)", "2010 – 2011", "J2EE, Spring, Hibernate"),
    ("C/C++ / Java Web Programmer", "Telefónica de España (vía IBM)", "Telefónica de España (via IBM)", "2009 – 2010", "Web Services, Spring, Pro*C"),
    ("Programmer", "Tharsis-IT S.A.", "Tharsis-IT S.A.", "2007 – 2009", "Delphi, C/C++, Oracle"),
]

PRONOSTICOS = {
    "nombre": {"es": "Pronósticos — app Android de lotería", "en": "Pronósticos — Android lottery app"},
    "fecha": "2026",
    "stack": "React Native 0.87 · TypeScript · Jest · Android",
    "puntos": {
        "es": [
            "App completa en React Native (nueva arquitectura) y TypeScript: lectura de tickets con la cámara, resultados y avisos de premios, estadísticas y copias de seguridad.",
            "Más de 320 pruebas automatizadas con Jest y más de 35 versiones publicadas, desarrollada con Claude Code.",
        ],
        "en": [
            "Full React Native (new architecture) and TypeScript app: ticket scanning with the camera, results and prize alerts, statistics and backups.",
            "Over 320 automated tests with Jest and over 35 released versions, built with Claude Code.",
        ],
    },
}

HABILIDADES = {
    "es": [
        ("Lenguajes", ["Java", "TypeScript", "JavaScript", "SQL / PL/SQL", "PHP", "C/C++"]),
        ("Backend", ["Spring", "Hibernate", "Node.js", "APIs RESTful", "SOAP"]),
        ("Frontend y mobile", ["React", "Redux", "React Native", "Angular", "Android", "iOS"]),
        ("Bases de datos", ["PostgreSQL", "Oracle", "SQL Server", "MySQL", "MongoDB", "Supabase"]),
        ("Arquitectura", ["Microservicios", "DDD", "SOLID", "Clean Code"]),
        ("Cloud y prácticas", ["Azure", "CI/CD", "Git", "Jest", "Scrum"]),
        ("IA para desarrollo", ["Claude Code", "GitHub Copilot"]),
    ],
    "en": [
        ("Languages", ["Java", "TypeScript", "JavaScript", "SQL / PL/SQL", "PHP", "C/C++"]),
        ("Backend", ["Spring", "Hibernate", "Node.js", "RESTful APIs", "SOAP"]),
        ("Frontend & mobile", ["React", "Redux", "React Native", "Angular", "Android", "iOS"]),
        ("Databases", ["PostgreSQL", "Oracle", "SQL Server", "MySQL", "MongoDB", "Supabase"]),
        ("Architecture", ["Microservices", "DDD", "SOLID", "Clean Code"]),
        ("Cloud & practices", ["Azure", "CI/CD", "Git", "Jest", "Scrum"]),
        ("AI for development", ["Claude Code", "GitHub Copilot"]),
    ],
}

EDUCACION = {
    "es": [("Lic. en Ciencias de la Computación", "Universidad de Buenos Aires (UBA) · En curso"),
           ("Bachiller en Informática", "E.E.M. N.º 7 Roberto Arlt · 2005")],
    "en": [("BSc in Computer Science", "University of Buenos Aires (UBA) · In progress"),
           ("Secondary Diploma in Computing", "E.E.M. N.º 7 Roberto Arlt · 2005")],
}

CURSOS = {
    "es": [("DevOps, APIs y Microservicios", "2024"), ("SOLID y Clean Code", "2024"),
           ("Arquitectura de Software Moderna: DDD, Eventos, Microservicios", "2024")],
    "en": [("DevOps, APIs & Microservices", "2024"), ("SOLID & Clean Code", "2024"),
           ("Modern Software Architecture: DDD, Events, Microservices", "2024")],
}

IDIOMAS = {
    "es": [("Español", "Nativo"), ("Inglés", "Intermedio avanzado (B2)")],
    "en": [("Spanish", "Native"), ("English", "Upper-intermediate (B2)")],
}


def periodo(t, lang):
    m = MESES[lang]
    d = f"{m[t['desde'][0]-1]} {t['desde'][1]}"
    h = ACTUAL[lang] if t["hasta"] is None else f"{m[t['hasta'][0]-1]} {t['hasta'][1]}"
    return f"{d} – {h}"

GALERU = {
    "nombre": {"es": "Galerú — galería de tiendas online", "en": "Galerú — online store marketplace"},
    "fecha": "2026",
    "stack": "React 19 · Redux Toolkit · Supabase (PostgreSQL) · Node.js · Express",
    "puntos": {
        "es": [
            "Plataforma web multi-tienda (antes Azuron): catálogo, carrito, pedidos, cupones, recompensas por compra, planes pagos y sorteos con reserva de números en tiempo real.",
            "Backend en Supabase: PostgreSQL con funciones RPC y triggers, Auth, Storage, Realtime, Edge Functions y tareas programadas con pg_cron.",
            "SEO con prerender y sitemap, carga masiva desde Excel, afiches con QR, monitoreo con Sentry y CI en GitHub Actions; autohospedada con PM2 y Cloudflare Tunnel.",
        ],
        "en": [
            "Multi-store web platform (formerly Azuron): catalog, cart, orders, coupons, purchase rewards, paid plans and raffles with real-time number booking.",
            "Supabase backend: PostgreSQL with RPC functions and triggers, Auth, Storage, Realtime, Edge Functions and scheduled jobs with pg_cron.",
            "SEO with prerendering and sitemap, bulk upload from Excel, QR posters, Sentry monitoring and CI on GitHub Actions; self-hosted with PM2 and Cloudflare Tunnel.",
        ],
    },
}

ACADEMIAS = {
    "nombre": {"es": "Full Stack Academy y Java Academy — formación interactiva", "en": "Full Stack Academy & Java Academy — interactive learning"},
    "fecha": "2026",
    "stack": "React · Vite · Web Workers · WebAssembly (sql.js) · Judge0",
    "puntos": {
        "es": [
            "16 academias en español, de los fundamentos web a producción (frontend, backend, datos, APIs, testing, DevOps y arquitectura), con lecciones, ejercicios y exámenes.",
            "Ejemplos que se ejecutan en vivo: JavaScript en Web Workers, SQL con SQLite en WebAssembly, vistas previas aisladas de React, React Native y Angular, y Java/Node.js con un compilador real (Judge0).",
        ],
        "en": [
            "16 academies in Spanish, from web fundamentals to production (frontend, backend, data, APIs, testing, DevOps and architecture), with lessons, exercises and exams.",
            "Examples that run live: JavaScript in Web Workers, SQL with SQLite in WebAssembly, sandboxed React, React Native and Angular previews, and Java/Node.js on a real compiler (Judge0).",
        ],
    },
}

PROYECTOS = [GALERU, PRONOSTICOS, ACADEMIAS]
