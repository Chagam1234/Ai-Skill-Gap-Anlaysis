// Client-side intelligence and offline datasets for seamless Vercel static & serverless deployment

const DEFAULT_USER = {
  name: 'Ananya Sharma',
  email: 'ananya@example.com',
  degree: 'B.Tech',
  branch: 'Computer Science & Engineering',
  target_role: 'data-analyst',
  career_goals: 'Secure a high-impact Data Analyst or Business Intelligence role.',
  skills: [
    { name: 'Python', level: 'Intermediate' },
    { name: 'SQL', level: 'Intermediate' },
    { name: 'Excel', level: 'Beginner' },
    { name: 'Power BI', level: 'No Knowledge' },
    { name: 'Statistics', level: 'Basic' },
    { name: 'Git', level: 'Beginner' },
    { name: 'Communication', level: 'Advanced' },
    { name: 'Problem Solving', level: 'Advanced' }
  ],
  certifications: ['Coursera Data Analysis with Python', 'HackerRank SQL Basic'],
  projects: ['E-Commerce Sales Analysis in Excel', 'Student Performance Classifier'],
  interests: ['Data Analytics', 'Business Intelligence', 'Machine Learning']
};

const DEFAULT_COURSES = [
  {
    id: 'c-1',
    title: 'Excel for Data Analysis',
    provider: 'Coursera',
    rating: 4.6,
    level: 'Beginner',
    duration: '14 hrs',
    skills: ['Excel', 'Pivot Tables', 'Data Cleaning', 'VLOOKUP'],
    url: 'https://www.coursera.org/learn/excel-data-analysis'
  },
  {
    id: 'c-2',
    title: 'Power BI Crash Course',
    provider: 'Udemy',
    rating: 4.5,
    level: 'Beginner',
    duration: '16 hrs',
    skills: ['Power BI', 'Data Modeling', 'DAX', 'Dashboards'],
    url: 'https://www.udemy.com/course/powerbi-complete-guide'
  },
  {
    id: 'c-3',
    title: 'Statistics for Data Science',
    provider: 'Coursera',
    rating: 4.7,
    level: 'Intermediate',
    duration: '22 hrs',
    skills: ['Statistics', 'Probability', 'Hypothesis Testing', 'A/B Testing'],
    url: 'https://www.coursera.org/learn/statistics-data-science'
  },
  {
    id: 'c-4',
    title: 'Data Analysis with Python',
    provider: 'Udemy',
    rating: 4.6,
    level: 'Intermediate',
    duration: '20 hrs',
    skills: ['Python', 'Pandas', 'NumPy', 'Data Visualization'],
    url: 'https://www.udemy.com/course/python-for-data-analysis'
  },
  {
    id: 'c-5',
    title: 'The Complete SQL Bootcamp',
    provider: 'Udemy',
    rating: 4.8,
    level: 'Beginner',
    duration: '18 hrs',
    skills: ['SQL', 'PostgreSQL', 'Joins', 'Aggregations'],
    url: 'https://www.udemy.com/course/the-complete-sql-bootcamp'
  },
  {
    id: 'c-6',
    title: 'Machine Learning Specialization',
    provider: 'Coursera',
    rating: 4.9,
    level: 'Intermediate',
    duration: '40 hrs',
    skills: ['Machine Learning', 'Python', 'Scikit-Learn'],
    url: 'https://www.coursera.org/specializations/machine-learning-introduction'
  }
];

const DEFAULT_PROJECTS = [
  {
    id: 'p-1',
    title: 'Executive E-Commerce Sales & Profit Dashboard',
    target_roles: ['data-analyst', 'python-developer'],
    difficulty: 'Beginner',
    estimated_hours: 15,
    summary: 'Clean, transform, and model 500,000+ retail sales records into interactive executive dashboards tracking KPI margins, customer retention, and regional performance.',
    steps: [
      'Extract raw transactional CSV datasets and perform cleaning in Excel/Power Query.',
      'Construct a star schema data model linking sales, customers, and geography.',
      'Formulate custom DAX measures for Year-over-Year (YoY) revenue and profit margins.',
      'Design interactive Power BI visuals with drill-down filters and tooltips.'
    ],
    resume_bullets: [
      'Engineered an interactive Power BI sales dashboard processing 500k+ records, providing C-level visibility into gross margins.',
      'Standardized automated ETL workflows in Power Query, cutting weekly reporting time by 4 hours.'
    ]
  },
  {
    id: 'p-2',
    title: 'Customer Churn Prediction & Retention Engine',
    target_roles: ['data-scientist', 'data-analyst', 'machine-learning-engineer'],
    difficulty: 'Intermediate',
    estimated_hours: 25,
    summary: 'Build an end-to-end predictive machine learning pipeline that forecasts subscriber churn with 88% ROC-AUC and highlights top risk factors using SHAP explainability.',
    steps: [
      'Conduct exploratory data analysis (EDA) with Seaborn and Pandas on customer telemetry.',
      'Engineer predictive features: tenure bands, payment volatility, and support ticket velocity.',
      'Train and tune Random Forest and XGBoost classifiers using cross validation.',
      'Deploy feature importance and SHAP summary plots for stakeholder actionability.'
    ],
    resume_bullets: [
      'Developed a churn prediction model using Scikit-Learn achieving 0.88 ROC-AUC on 100k customer records.',
      'Identified top 5 churn risk indicators using SHAP values, enabling targeted retention strategies.'
    ]
  },
  {
    id: 'p-3',
    title: 'High-Throughput Microservice API with FastAPI',
    target_roles: ['python-developer', 'full-stack-developer'],
    difficulty: 'Intermediate',
    estimated_hours: 20,
    summary: 'Architect an asynchronous RESTful microservice handling user authentication, rate limiting, and cached queries capable of serving 2,500+ requests per second.',
    steps: [
      'Define Pydantic schema validation and SQLAlchemy 2.0 database models.',
      'Implement OAuth2 JWT bearer token authentication with password hashing (bcrypt).',
      'Integrate Redis caching layer to reduce database reads on hot query endpoints.',
      'Package service into multi-stage Docker container with healthcheck monitoring.'
    ],
    resume_bullets: [
      'Built an asynchronous REST API in FastAPI handling 2,500+ req/sec with sub-30ms latency.',
      'Implemented Redis caching layer decreasing PostgreSQL read query loads by 65%.'
    ]
  }
];

const DEFAULT_QUIZ = [
  {
    id: 'q-1',
    category: 'Technical',
    skill: 'Python',
    question: 'In Python, what is the time complexity of looking up a key in a dictionary on average?',
    options: ['O(1)', 'O(n)', 'O(log n)', 'O(n^2)'],
    correct_index: 0
  },
  {
    id: 'q-2',
    category: 'Technical',
    skill: 'SQL',
    question: 'Which SQL clause is used to filter the results of an aggregate function (e.g., COUNT, SUM)?',
    options: ['WHERE', 'HAVING', 'GROUP BY', 'ORDER BY'],
    correct_index: 1
  },
  {
    id: 'q-3',
    category: 'Technical',
    skill: 'Data Analysis',
    question: 'Which metric is best suited to describe the central tendency of a dataset with extreme outliers?',
    options: ['Mean', 'Median', 'Standard Deviation', 'Variance'],
    correct_index: 1
  },
  {
    id: 'q-4',
    category: 'Technical',
    skill: 'Machine Learning',
    question: 'Which technique is primarily used to prevent overfitting in a machine learning model?',
    options: ['Regularization (L1/L2)', 'Increasing model parameters', 'Removing test data', 'Removing early stopping'],
    correct_index: 0
  },
  {
    id: 'q-5',
    category: 'Technical',
    skill: 'Power BI & Excel',
    question: 'In Power BI, which language is primarily used for creating custom calculations and measures?',
    options: ['M Language', 'DAX (Data Analysis Expressions)', 'R', 'VBA'],
    correct_index: 1
  },
  {
    id: 'q-6',
    category: 'Aptitude',
    skill: 'Logical Reasoning',
    question: 'If a machine produces 120 widgets in 15 minutes, how many widgets will it produce in 2.5 hours?',
    options: ['1,000', '1,200', '1,500', '1,800'],
    correct_index: 1
  },
  {
    id: 'q-7',
    category: 'Aptitude',
    skill: 'Data Interpretation',
    question: 'Company revenue grew from $200,000 to $250,000. What is the percentage increase?',
    options: ['20%', '25%', '30%', '50%'],
    correct_index: 1
  },
  {
    id: 'q-8',
    category: 'Soft Skills',
    skill: 'Team Collaboration',
    question: 'During sprint review, a colleague presents a feature with a noticeable flaw. What is the best response?',
    options: [
      'Call out the flaw immediately in front of stakeholders to protect project quality.',
      'Ask clarifying questions respectfully and offer to pair afterwards to review edge cases.',
      'Ignore the issue since it is not your assigned ticket.',
      'Email the project manager privately complaining about their work.'
    ],
    correct_index: 1
  }
];

const DEFAULT_CAREERS = [
  {
    id: 'data-analyst',
    title: 'Data Analyst',
    category: 'Data & AI',
    short_description: 'Transform data into actionable insights, dashboards, and strategic business recommendations.',
    match_percentage: 85,
    demand_level: 'High',
    avg_salary: '$75,000 - $105,000',
    total_skills: 20,
    top_skills: ['Excel', 'SQL', 'Power BI', 'Python', 'Statistics']
  },
  {
    id: 'python-developer',
    title: 'Python Developer',
    category: 'Software Engineering',
    short_description: 'Build scalable server-side systems, web microservices, and automation pipelines with Python.',
    match_percentage: 82,
    demand_level: 'High',
    avg_salary: '$85,000 - $120,000',
    total_skills: 18,
    top_skills: ['Python', 'FastAPI', 'REST APIs', 'SQL', 'Git']
  },
  {
    id: 'full-stack-developer',
    title: 'Full Stack Developer',
    category: 'Software Engineering',
    short_description: 'Craft end-to-end web experiences combining responsive frontends, sturdy APIs, and scalable databases.',
    match_percentage: 72,
    demand_level: 'High',
    avg_salary: '$80,000 - $125,000',
    total_skills: 20,
    top_skills: ['React', 'JavaScript', 'Node.js', 'HTML & CSS', 'SQL']
  },
  {
    id: 'data-scientist',
    title: 'Data Scientist',
    category: 'Data & AI',
    short_description: 'Harness machine learning, deep learning, and advanced statistical models to solve complex predictive problems.',
    match_percentage: 68,
    demand_level: 'Very High',
    avg_salary: '$110,000 - $155,000',
    total_skills: 22,
    top_skills: ['Machine Learning', 'Python', 'Statistics', 'Deep Learning', 'SQL']
  },
  {
    id: 'machine-learning-engineer',
    title: 'Machine Learning Engineer',
    category: 'Data & AI',
    short_description: 'Design, train, optimize, and deploy production-scale ML systems and inference pipelines.',
    match_percentage: 60,
    demand_level: 'Very High',
    avg_salary: '$120,000 - $170,000',
    total_skills: 22,
    top_skills: ['PyTorch', 'MLOps', 'Docker', 'Python', 'Scikit-Learn']
  },
  {
    id: 'cloud-devops-engineer',
    title: 'Cloud & DevOps Engineer',
    category: 'Cloud & Infrastructure',
    short_description: 'Automate infrastructure, maintain scalable cloud clusters, and implement seamless CI/CD delivery pipelines.',
    match_percentage: 54,
    demand_level: 'Very High',
    avg_salary: '$105,000 - $150,000',
    total_skills: 18,
    top_skills: ['Linux', 'Docker', 'Kubernetes', 'AWS', 'Terraform']
  },
  {
    id: 'cybersecurity-analyst',
    title: 'Cybersecurity Analyst',
    category: 'Security',
    short_description: 'Protect digital infrastructure, investigate security incidents, and conduct vulnerability assessments.',
    match_percentage: 48,
    demand_level: 'Very High',
    avg_salary: '$90,000 - $135,000',
    total_skills: 18,
    top_skills: ['Networking', 'Linux Security', 'SIEM', 'Penetration Testing', 'OWASP']
  }
];

function getLocalGapData(roleId = 'data-analyst') {
  if (roleId === 'data-analyst') {
    return {
      target_role_id: 'data-analyst',
      target_role_title: 'Data Analyst',
      total_skills_required: 20,
      user_skills_count: 8,
      overall_match_percentage: 40,
      matched_skills_count: 8,
      matched_skills_pct: 40,
      partial_skills_count: 4,
      partial_skills_pct: 20,
      missing_skills_count: 8,
      missing_skills_pct: 40,
      details: [
        { skill: 'Python', required_level: 'Advanced', your_level: 'Intermediate', gap: 'Medium', category: 'Programming' },
        { skill: 'SQL', required_level: 'Intermediate', your_level: 'Intermediate', gap: 'No Gap', category: 'Databases' },
        { skill: 'Excel', required_level: 'Intermediate', your_level: 'Beginner', gap: 'High', category: 'Data Tools' },
        { skill: 'Power BI', required_level: 'Intermediate', your_level: 'No Knowledge', gap: 'High', category: 'Visualization' },
        { skill: 'Statistics', required_level: 'Intermediate', your_level: 'Basic', gap: 'Medium', category: 'Mathematics' },
        { skill: 'Tableau', required_level: 'Intermediate', your_level: 'No Knowledge', gap: 'High', category: 'Visualization' },
        { skill: 'Data Cleaning', required_level: 'Advanced', your_level: 'Advanced', gap: 'No Gap', category: 'Data Processing' },
        { skill: 'Data Storytelling', required_level: 'Intermediate', your_level: 'Intermediate', gap: 'No Gap', category: 'Soft Skills' },
        { skill: 'Communication', required_level: 'Advanced', your_level: 'Advanced', gap: 'No Gap', category: 'Soft Skills' },
        { skill: 'Problem Solving', required_level: 'Advanced', your_level: 'Advanced', gap: 'No Gap', category: 'Soft Skills' }
      ],
      roadmap: [
        { step: 1, title: 'Excel Basics', level: 'Beginner', duration: '10 hrs', icon: 'table', topics: ['Formulas & VLOOKUP', 'Pivot Tables', 'Data Cleaning', 'Conditional Formatting'] },
        { step: 2, title: 'Power BI', level: 'Beginner', duration: '15 hrs', icon: 'bar-chart-2', topics: ['Data Modeling', 'DAX Essentials', 'Interactive Visuals', 'Power Query'] },
        { step: 3, title: 'Statistics', level: 'Intermediate', duration: '12 hrs', icon: 'trending-up', topics: ['Descriptive & Inferential Stats', 'Hypothesis Testing', 'Probability', 'Variance Analysis'] },
        { step: 4, title: 'Advanced Data Analysis', level: 'Advanced', duration: '20 hrs', icon: 'pie-chart', topics: ['Python with Pandas & NumPy', 'SQL Complex Joins', 'Executive Reporting', 'End-to-End Capstone'] }
      ]
    };
  }

  // Dynamic fallback for other roles
  const career = DEFAULT_CAREERS.find(c => c.id === roleId) || DEFAULT_CAREERS[0];
  return {
    target_role_id: career.id,
    target_role_title: career.title,
    total_skills_required: career.total_skills,
    user_skills_count: 8,
    overall_match_percentage: career.match_percentage,
    matched_skills_count: Math.round(career.total_skills * (career.match_percentage / 100)),
    matched_skills_pct: career.match_percentage,
    partial_skills_count: 3,
    partial_skills_pct: 15,
    missing_skills_count: Math.max(0, career.total_skills - Math.round(career.total_skills * (career.match_percentage / 100)) - 3),
    missing_skills_pct: Math.max(0, 100 - career.match_percentage - 15),
    details: career.top_skills.map((s, idx) => ({
      skill: s,
      required_level: 'Intermediate',
      your_level: idx < 2 ? 'Intermediate' : 'Beginner',
      gap: idx < 2 ? 'No Gap' : 'Medium',
      category: 'Core'
    })),
    roadmap: [
      { step: 1, title: 'Core Foundations', level: 'Beginner', duration: '15 hrs', topics: ['Syntax & Basics', 'Standard Tools'] },
      { step: 2, title: 'Intermediate Applications', level: 'Intermediate', duration: '20 hrs', topics: ['Architectures', 'Data Pipelines'] },
      { step: 3, title: 'Advanced Capstone', level: 'Advanced', duration: '25 hrs', topics: ['Production Deployment', 'Optimization'] }
    ]
  };
}

function getLocalChatResponse(message, user, gapData) {
  const msg = message.toLowerCase().trim();
  const name = (user.name || 'Learner').split(' ')[0];
  const targetRole = gapData?.target_role_title || 'Data Analyst';
  const matchPct = gapData?.overall_match_percentage || 40;

  if (msg.includes('which career') || msg.includes('best career')) {
    return {
      reply: `Hello ${name}! Based on your current profile, your top matching path is **${targetRole}** with a **${matchPct}% match rate**.\n\n• **Top Strengths**: Solid foundation in Python and SQL.\n• **Alternative Options**: Python Developer (82% match) and Data Scientist (68% match).\n\n👉 **Action Plan**: Focus on closing your high-priority gaps in Excel and Power BI to cross the 80% mark!`,
      suggestions: ['What skills should I learn for Data Science?', 'What project should I build?', 'Show my learning roadmap']
    };
  } else if (msg.includes('data science')) {
    return {
      reply: `For transitioning into **Data Science**, ${name}:\n\n1. **Core Mathematics & Statistics**: Deepen hypothesis testing, A/B testing, and variance analysis.\n2. **Machine Learning Algorithms**: Master regression, tree ensembles (Random Forest, XGBoost), and Scikit-Learn.\n3. **Feature Engineering**: Pandas and NumPy for complex manipulation.\n\n💡 *Pro-tip*: You already have a strong start with **Python**; pair it with our recommended *Statistics for Data Science* course!`,
      suggestions: ['How can I improve my Python skills?', 'What project should I build?', 'Which career is best for me?']
    };
  } else if (msg.includes('python')) {
    return {
      reply: `Great question! To elevate your Python skills to **Advanced** for ${targetRole} roles:\n\n1. **Master Idiomatic Python**: Practice decorators, generators, context managers, and type hints.\n2. **Clean Code & Testing**: Write unit tests using pytest and follow PEP 8 standards.\n3. **Build Real Systems**: Write asynchronous REST APIs with FastAPI or build end-to-end data pipelines with Pandas.\n\nCheck out the **Data Analysis with Python** course in your dashboard for hands-on labs!`,
      suggestions: ['What project should I build?', 'Am I ready for a software developer job?', 'Which career is best for me?']
    };
  } else if (msg.includes('project')) {
    return {
      reply: `To maximize your resume impact for **${targetRole}**, build these projects:\n\n1. **Executive E-Commerce Sales & Profit Dashboard** *(Beginner-Friendly)*: Power BI, DAX, Excel.\n2. **Customer Churn Prediction & Retention Engine** *(Intermediate)*: Python, Pandas, Scikit-Learn, SHAP.\n\nYou can view full step-by-step guides in the **Project Ideas** tab!`,
      suggestions: ['Am I ready for a software developer job?', 'How can I improve my Python skills?', 'Which career is best for me?']
    };
  } else {
    return {
      reply: `Thank you for asking, ${name}! As your AI Career Guidance Mentor, I'm analyzing your profile for **${targetRole}**.\n\nYour current skill match is **${matchPct}%**. Focus on mastering Power BI and Statistics to fast-track your job readiness!`,
      suggestions: ['Which career is best for me?', 'What skills should I learn for Data Science?', 'What project should I build?']
    };
  }
}
