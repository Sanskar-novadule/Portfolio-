#!/usr/bin/env python3
"""Usage: python apply_update.py path/to/index.html
Adds the Projects section (filters, cards, detail pages), refreshes skills,
journey, hero text and chatbot facts. Keeps everything else (3D scene, photo,
chatbot, theme) untouched. A backup index.backup.html is written first."""
import sys, shutil, os
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
if 'id="projects"' in s:
    sys.exit("Already updated (id=projects exists).")
shutil.copy(p, os.path.join(os.path.dirname(os.path.abspath(p)), "index.backup.html"))

def rep(old, new, all_=False):
    global s
    assert old in s, "Anchor not found: " + old[:60]
    s = s.replace(old, new) if all_ else s.replace(old, new, 1)

CSS = r'''
.pf{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 22px}
.pf button{font:inherit;font-size:.88rem;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:none;color:var(--ink);cursor:pointer;transition:transform .2s}
.pf button:hover{transform:translateY(-2px)}.pf button[aria-pressed=true]{background:var(--accent);color:var(--bg);border-color:var(--accent)}
.pg{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px;text-align:left}
.pc{display:flex;flex-direction:column;padding:22px;border-radius:22px;border:1px solid var(--line);background:color-mix(in srgb,var(--bg) 55%,transparent);transition:transform .25s,border-color .25s;animation:pin .6s both}
@keyframes pin{from{opacity:0;transform:translateY(18px)}}
.pc:hover{transform:translateY(-4px);border-color:var(--accent)}.pc.act{border-color:var(--accent2);box-shadow:0 0 28px -10px var(--accent2)}
.pc .meta{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:.78rem;color:var(--soft);margin-bottom:8px}
.pc h3{font-size:1.12rem}.pc p{font-size:.93rem;flex:1}.pc .tags span{font-size:.78rem;padding:4px 10px}
.st{padding:3px 10px;border-radius:999px;border:1px solid var(--accent);color:var(--accent);font-size:.74rem;font-weight:650}.st.wip{border-color:var(--accent2);color:var(--accent2)}
.star{color:var(--accent2);font-weight:700}
.pb{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}.pb .btn{padding:9px 16px;font-size:.86rem;cursor:pointer;font-family:inherit;border:0}.pb .btn.ghost{border:1px solid var(--line)}
.pm{position:fixed;inset:0;z-index:12;display:none;align-items:flex-start;justify-content:center;padding:calc(env(safe-area-inset-top,0px) + 14px) 12px 14px;background:rgba(0,0,0,.58);overflow-y:auto}.pm.open{display:flex}
.pm-b{width:min(860px,100%);border-radius:24px;background:var(--bg);color:var(--ink);border:1px solid var(--line);padding:28px;position:relative;margin:auto 0;text-align:left;animation:pin .35s both}
.pm-b h2{font-size:clamp(1.5rem,4vw,2.1rem);margin-right:36px}.pm-b h4{margin:22px 0 8px;font-family:"Bricolage Grotesque",system-ui,sans-serif;font-size:1.02rem;color:var(--accent)}
.pm-b ul,.pm-b ol{margin:0;padding-left:20px;color:var(--soft)}.pm-b li{margin:3px 0}.pm-b p{font-size:.98rem}
.pm-x{position:absolute;top:12px;right:14px;width:38px;height:38px;border-radius:50%;border:1px solid var(--line);background:none;color:var(--ink);font-size:1.3rem;cursor:pointer}
.af{display:flex;flex-wrap:wrap;align-items:center;gap:6px}.af span{padding:8px 12px;border:1px solid var(--line);border-radius:12px;font-size:.84rem}.af i{color:var(--soft);font-style:normal}
.pm-n{font-size:.88rem;color:var(--soft);border-left:3px solid var(--accent2);padding-left:12px;margin:8px 0}
body.lock{overflow:hidden}
@media (prefers-reduced-motion:reduce){.pc,.pm-b{animation:none}}
'''

SECTION = r'''
<section id="projects" data-g="C">
  <div class="panel wide">
    <h2>Projects</h2>
    <p>Real builds across Generative AI, Agentic AI, machine learning, deep learning and full stack. Each card shows its honest status, and the detail page has architecture, workflow and what I personally built.</p>
    <div class="pf" id="pf" role="group" aria-label="Filter projects"></div>
    <div class="pg" id="pg"></div>
  </div>
</section>
'''

MODAL = r'''
<div class="pm" id="pm" role="dialog" aria-modal="true" aria-label="Project details"><div class="pm-b" id="pmb"></div></div>
<script>
(function(){
var P=[
{id:"novahire",t:"NovaHire Privacy Policy AI Chatbot",c:"Generative AI | RAG | Conversational AI",f:["Generative AI"],s:"Developed",ft:1,co:"Novadule Technologies Pvt. Ltd.",
d:"Document-grounded chatbot that answers privacy-policy questions in natural language using RAG.",
k:["Python","FastAPI","LangChain","Gemini API","FAISS"],
tech:["Python","FastAPI","LangChain","Google Gemini API","Large Language Models","Sentence Transformers","FAISS Vector Database","PyPDF","REST APIs","Retrieval-Augmented Generation","Prompt Engineering"],
o:"An intelligent document-based conversational AI chatbot that answers questions about privacy policies. It retrieves relevant passages from policy documents and generates context-aware answers with an LLM. The objective is to improve access to policy information and reduce unsupported LLM answers through document-grounded retrieval.",
pr:"Privacy policies are long and hard to understand. This app lets users ask in plain language instead of searching whole documents manually.",
fe:["PDF document ingestion","Automated text extraction","Document chunking","Text embedding generation","Vector-based document storage","Semantic similarity search","Context-aware question answering","Document-grounded LLM responses","FastAPI backend integration","Natural language query processing"],
ar:"PDF Documents → Text Extraction → Text Chunking → Embedding Model → FAISS Vector DB → User Query → Similarity Search → Context Retrieval → LLM → Generated Response",
wf:["Load privacy policy PDFs","Extract text with PDF libraries","Split documents into chunks","Convert chunks to vector embeddings","Store embeddings in FAISS","Accept questions through backend APIs","Convert questions to query embeddings","Retrieve semantically relevant chunks","Build prompts containing retrieved context","Generate answers with the LLM","Return responses via FastAPI endpoints"],
mc:"Designed and implemented the RAG workflow, document processing pipeline, embedding generation, semantic retrieval, prompt construction, LLM integration and backend API development."},
{id:"whatsapp",t:"WhatsApp AI Automation & Business Agent",c:"Agentic AI | Workflow Automation | Conversational AI",f:["Agentic AI","Automation"],s:"Core automation implemented",ft:1,
d:"AI-powered WhatsApp agent that automates customer conversations through n8n workflows and Meta Cloud API.",
k:["n8n","WhatsApp Cloud API","LLMs","Webhooks","VPS"],
tech:["n8n","Meta WhatsApp Cloud API","Large Language Models","AI Agents","REST APIs","Webhooks","JSON","Contabo VPS","Nginx","Workflow Automation"],
o:"An AI-powered WhatsApp business automation system that lets organizations automate customer conversations, share service information, handle common queries and guide users through business workflows. It integrates WhatsApp Cloud API with n8n workflows, webhooks, external APIs and AI-powered processing.",
pr:"Businesses spend significant time answering repetitive customer queries, appointment requests and service questions. This automates routine conversations and improves accessibility.",
fe:["Automated WhatsApp responses","AI-powered conversational workflows","Incoming message processing","Webhook-based event handling","Customer query classification","Interactive business menus","Appointment inquiry workflows","Treatment and service information","Customer support routing","External API integration","Cloud-hosted automation"],
ar:"WhatsApp User → Meta Cloud API → Webhook → n8n Workflow → Message Processing → AI Agent or Business Logic → External APIs → WhatsApp Response",
wf:["Configure Meta WhatsApp Cloud API","Connect message events to a webhook","Receive payloads in n8n","Extract sender info and message content","Route messages by requirement","Run predefined workflows or AI processing","Retrieve relevant business information","Generate a response","Send it through WhatsApp Cloud API","Host the workflows on a cloud VPS"],
mc:"Designed automation workflows, configured webhooks, integrated Meta Cloud API, developed conversational business logic, handled API payloads and configured VPS-based deployment.",
n:["The clinic workflow is the documented implementation. Restaurants, gyms, hospitals and support businesses are adaptable use cases.","Benefits: automated repetitive conversations, reduced manual support workload, faster interaction, scalable workflows."]},
{id:"churn",t:"Customer Churn Prediction & Revenue Forecasting",c:"Machine Learning | Predictive Analytics | Business Intelligence",f:["Machine Learning","Data Analytics"],s:"Under development, preprocessing implemented",w:1,ft:1,
d:"Predicts which telecom customers may leave and estimates monthly revenue at risk.",
k:["Python","Pandas","Scikit-learn","XGBoost","LightGBM"],
tech:["Python","Pandas","NumPy","Scikit-learn","Matplotlib","Seaborn","Random Forest","XGBoost","LightGBM","Feature Engineering","Predictive Analytics"],
o:"A machine learning system designed to identify customers likely to discontinue a service and estimate the revenue tied to that churn, using demographics, subscription, usage, billing and contract details.",
pr:"Churn hurts revenue and retention. Spotting high-risk customers before they leave lets businesses plan targeted retention strategies.",
fe:["Customer data preprocessing","Exploratory data analysis","Categorical feature encoding","Correlation analysis","Churn classification","Churn probability estimation","Customer risk categorization","Revenue-at-risk estimation","Model comparison","Business retention insights"],
ar:"Customer Dataset → Data Cleaning → EDA → Feature Engineering → Feature Encoding → Model Training → Churn Probability → Revenue Risk Analysis → Business Insights",
wf:["Load customer data with Pandas","Remove unnecessary identifiers","Inspect missing values and data types","Encode categorical variables","Analyze feature relationships with churn","Select relevant features","Split into train and test sets","Train and compare classifiers","Evaluate with accuracy, precision, recall, F1 and ROC-AUC","Estimate churn probabilities","Calculate monthly revenue at risk"],
mc:"Worked on dataset preparation, customer data analysis, categorical encoding, correlation visualization and feature selection. Model training, final evaluation and the revenue-risk implementation are remaining milestones.",
n:["Dataset: telecom customer churn data, about 7,043 records and 21 features.","Revenue formula: Expected Monthly Revenue at Risk = Churn Probability × Monthly Charges.","The listed algorithms are part of the model experimentation plan; no results are claimed yet."]},
{id:"ecom",t:"E-Commerce Sales Analysis & Forecasting System",c:"Machine Learning | Data Analytics | MLOps",f:["Machine Learning","Data Analytics","Automation"],s:"Dashboard and deployment implemented",ft:1,
d:"Streamlit analytics dashboard for sales trends and forecasting, deployed on Windows Server with CI/CD.",
k:["Python","Streamlit","Scikit-learn","IIS","GitHub Actions"],
tech:["Python","Pandas","NumPy","Scikit-learn","Matplotlib","Streamlit","Windows Server","IIS","Application Request Routing","Reverse Proxy","NSSM","GitHub Actions","Self-Hosted GitHub Runner","Git and GitHub"],
o:"An interactive e-commerce analytics and sales forecasting application that analyzes historical sales data, identifies trends and supports data-driven planning through a Streamlit interface.",
pr:"E-commerce businesses generate large volumes of transactional data. Without analytics, trends, product performance and future opportunities are hard to see.",
fe:["Data preprocessing","Exploratory data analysis","Historical sales analysis","Sales trend visualization","Business performance analysis","Interactive dashboard","Sales forecasting workflow","Machine learning integration","Automated deployment infrastructure","Persistent background execution"],
ar:"E-Commerce Dataset → Preprocessing → EDA → Feature Engineering → Forecasting Workflow → Streamlit Dashboard",
ar2:"GitHub Repo → GitHub Actions → Self-Hosted Windows Runner → Streamlit App → NSSM Windows Service → IIS Reverse Proxy → Web Access",
wf:["Load historical sales data","Clean and preprocess transactions","Analyze sales patterns","Build business visualizations","Prepare the forecasting workflow","Present analytics in Streamlit","Run the app on port 8501","Register it as a Windows service with NSSM","Configure IIS and Application Request Routing","Set up the reverse proxy","Automate deployment with GitHub Actions and a self-hosted runner"],
mc:"Worked on data analysis, preprocessing, visualization, Streamlit dashboard development, Windows service configuration, IIS reverse proxy configuration and CI/CD deployment.",
n:["Service: EcommerceStreamlit, port 8501, IIS web server, NSSM process management. Repository: Ecommerce-Sales-Analysis-and-Forecasting-System.","The final forecasting algorithm and evaluation results are pending verification."]},
{id:"student",t:"Student Performance Prediction & Learning Analytics",c:"Deep Learning | Neural Networks | Educational Analytics",f:["Deep Learning"],s:"Currently in progress",w:1,act:1,
d:"My active deep learning project: predicting student performance with Artificial Neural Networks.",
k:["Python","Neural Networks","Scikit-learn","TensorFlow/Keras (proposed)"],
tech:["Python","Pandas","NumPy","Scikit-learn","Matplotlib","Seaborn","Artificial Neural Networks","TensorFlow and Keras (proposed)","Deep Learning","Feature Engineering"],
o:"A deep learning educational analytics project to predict student academic performance from demographic, academic, social, behavioral and family factors. It focuses on understanding ANNs and the complete deep learning model lifecycle.",
pr:"Institutions need ways to identify students who may need extra academic support. Predictive analytics can reveal performance patterns and support early intervention.",
fe:["Data preprocessing and readable column names","Exploratory analysis and visualization","Feature selection and encoding","Feature normalization","Neural network training","Performance prediction and evaluation","Flagging students needing support","Analytics dashboard (planned)"],
ar:"Student Dataset → Data Cleaning → EDA → Feature Engineering → Encoding and Scaling → Train/Val/Test Split → ANN → Evaluation → Prediction",
wf:["Complete dataset preparation","Rename columns for readability","Clean data and run EDA","Select input features","Prevent target leakage from grade features","Encode categorical features","Apply feature scaling","Split into train, validation and test sets","Build and train the ANN","Evaluate with MAE, RMSE and R²","Save the model, build a prediction API and dashboard, then deploy"],
mc:"Currently working on dataset understanding, data preparation, neural network fundamentals and planning the full deep learning workflow.",
fu:["Prediction API","Interactive dashboard","Deployment"],
n:["Dataset: student-por.csv (demographics, family background, study time, failures, support, absences, grades).","Proposed network: Input → Dense + ReLU → additional hidden layers → regularization → output (linear for grade prediction).","Concepts studied: perceptrons, forward and backpropagation, activations, loss functions, SGD/Momentum/Adam, L1/L2, dropout, batch normalization, early stopping.","Progress so far: requirements understood, dataset selected, column analysis started. Model implementation is in progress."]},
{id:"chat",t:"Real-Time Web Chat & Video Platform",c:"Full Stack Development | Real-Time Communication",f:["Full Stack"],s:"Core messaging done, advanced features in development",w:1,
d:"WhatsApp-inspired real-time chat built with React, SignalR and ASP.NET Core.",
k:["React","SignalR","ASP.NET Core","SQL Server","Tailwind"],
tech:["React.js","Vite","JavaScript","Tailwind CSS","Lucide Icons","Framer Motion","SignalR JS Client","C#","ASP.NET Core Web API","SignalR","Entity Framework Core","ASP.NET Core Identity","Microsoft SQL Server","WebRTC (planned)"],
o:"A WhatsApp-inspired platform for secure private messaging, group conversations, online presence and message history, with audio/video calling planned. SignalR provides persistent real-time communication and React the responsive frontend.",
pr:"",
fe:["Secure user authentication","Private one-to-one messaging","Real-time delivery and persistent storage","Online/offline status and last seen","Conversation history","Infinite scroll with cursor-based pagination","Duplicate message prevention","Automatic scrolling and responsive UI","Connection status management","Group creation"],
ar:"React Frontend ↔ SignalR Hub ↔ ASP.NET Core Backend ↔ Entity Framework Core ↔ SQL Server",
wf:["REST APIs handle authentication, user info and historical messages","SignalR handles real-time messages and presence updates","ChatHub, PresenceTracker and MessagesController on the backend","Component-based React UI with a custom useSignalR hook","Planned: WebRTC for audio/video streams with SignalR signaling"],
mc:"Developed the backend communication architecture, SignalR integration, authentication, database persistence, message pagination, presence tracking, frontend components and real-time event handling.",
ch:["Authentication errors during API integration","SignalR connection management","Message duplication","Historical message loading and infinite scroll","Automatic scrolling","Online/offline presence synchronization"],
fu:["Complete group messaging","Typing indicators","Voice and video calling","Incoming call notifications and accept/reject","Screen sharing","Media and document sharing","Delivery and read receipts"]},
{id:"societym",t:"SocietyM, Smart Society Management",c:"SaaS | Property Management | Full Stack",f:["SaaS","Full Stack"],s:"Working web application",live:"https://societym.vercel.app",
d:"Web app that digitizes flats, residents, maintenance bills, rent and reports for residential societies.",
k:["Web app","Role-based access","Vercel"],
tech:["Hosted on Vercel","Frontend, backend and database stack to be added after verifying the source code"],
o:"A web-based society and residential property management application that simplifies administration for societies, apartment complexes, property managers and flat owners, with centralized management of flats, occupancy, maintenance bills, rent and reports.",
pr:"Societies often rely on spreadsheets, paper records and manual communication for maintenance payments and resident data. SocietyM digitizes this in one platform.",
fe:["Role-based user management (Super Admin, Society Manager, Owner)","Society administration","Flat and owner management","Occupancy tracking","Maintenance bill management","Rent management","Administrative reports","Web-based dashboard"],
ar:"Web Frontend → Authentication and Role Management → Business Logic → Property and Billing Data → Management Dashboard",
wf:["Super Admin manages society accounts and platform operations","Society Manager handles flats, residents, bills, occupancy, rent and reports","Owners view their flat, maintenance and property records"],
mc:"Worked on application planning, society management workflows, role-based functionality, property management features, business requirements and web application development.",
fu:["Online payment gateway","Automated maintenance reminders","Visitor management","Complaint management","Digital notices","WhatsApp notifications","Advanced financial reports","Mobile application"]},
{id:"mall",t:"Mall Customer Segmentation & Spending Analytics",c:"Unsupervised ML | Customer Analytics",f:["Machine Learning","Data Analytics"],s:"Workflow developed, final results pending verification",w:1,
d:"K-Means customer segmentation workflow based on age, income and spending behavior.",
k:["Python","Scikit-learn","K-Means","Seaborn"],
tech:["Python","Pandas","NumPy","Scikit-learn","K-Means Clustering","Matplotlib","Seaborn","Exploratory Data Analysis","Feature Scaling"],
o:"A machine learning customer segmentation system that groups customers by demographics, annual income and spending behavior, helping businesses understand purchasing patterns and plan personalized marketing.",
pr:"Retailers often use one marketing strategy for customers who behave differently. Segmentation reveals meaningful groups for targeted campaigns.",
fe:["Demographic, income and spending-score analysis","Unsupervised clustering","Behavior visualization","Optimal cluster selection","Customer segment identification","Targeted marketing insights"],
ar:"Customer Dataset → Cleaning → EDA → Feature Selection → Feature Scaling → K-Means → Customer Segments → Visualization → Marketing Insights",
wf:["Load customer demographic and spending data","Inspect structure and missing values","Analyze age, income and spending distributions","Select clustering features and scale them","Use the Elbow Method for cluster count","Apply K-Means","Evaluate with Silhouette Score","Visualize groups and interpret segments"],
mc:"Worked on customer analytics, exploratory data analysis, clustering workflows, customer behavior interpretation and machine learning visualization.",
fu:["Customer spending prediction","Retail demand forecasting"],
n:["Illustrative segments (not verified results): high-income high-spending, high-income low-spending, low-income high-spending, budget-conscious and average-income customers."]}
];
var order=["novahire","whatsapp","churn","ecom","student","chat","societym","mall"];
P.sort(function(a,b){return order.indexOf(a.id)-order.indexOf(b.id)});
var cats=["All Projects","Generative AI","Agentic AI","Machine Learning","Deep Learning","Full Stack","Automation","SaaS","Data Analytics"];
var pf=document.getElementById("pf"),pg=document.getElementById("pg"),pm=document.getElementById("pm"),pmb=document.getElementById("pmb"),last=null;
function li(a,tag){return "<"+(tag||"ul")+">"+a.map(function(x){return "<li>"+x+"</li>"}).join("")+"</"+(tag||"ul")+">"}
function flow(s){return "<div class=\"af\">"+s.split(/\s[→↔]\s/).map(function(x){return "<span>"+x+"</span>"}).join("<i>›</i>")+"</div>"}
function badge(p){return "<span class=\"st"+(p.w?" wip":"")+"\">"+p.s+"</span>"}
function render(cat){
  pg.innerHTML="";
  P.forEach(function(p,i){
    if(cat!=="All Projects"&&p.f.indexOf(cat)<0)return;
    var c=document.createElement("article");c.className="pc"+(p.act?" act":"");c.style.animationDelay=(i*50)+"ms";
    c.innerHTML="<div class=\"meta\"><span>"+(p.ft?"<b class=\"star\">★ Featured</b> · ":"")+(p.act?"<b class=\"star\">● Active now</b> · ":"")+p.c.split(" | ")[0]+"</span>"+badge(p)+"</div><h3>"+p.t+"</h3><p>"+p.d+"</p><div class=\"tags\">"+p.k.map(function(x){return "<span>"+x+"</span>"}).join("")+"</div><div class=\"pb\"><button class=\"btn\" data-id=\""+p.id+"\">View Project Details</button>"+(p.live?"<a class=\"btn ghost\" href=\""+p.live+"\" target=\"_blank\" rel=\"noopener\">Live Demo</a>":"")+"</div>";
    pg.appendChild(c);
  });
}
cats.forEach(function(c,i){var b=document.createElement("button");b.textContent=c;b.setAttribute("aria-pressed",i===0);b.onclick=function(){[].forEach.call(pf.children,function(x){x.setAttribute("aria-pressed","false")});b.setAttribute("aria-pressed","true");render(c)};pf.appendChild(b)});
render("All Projects");
function openP(id,btn){
  var p=P.filter(function(x){return x.id===id})[0];last=btn;
  var h="<button class=\"pm-x\" aria-label=\"Close\">×</button><div class=\"meta\" style=\"display:flex;gap:10px;flex-wrap:wrap;align-items:center;color:var(--soft);font-size:.85rem\"><span>"+p.c+"</span>"+badge(p)+(p.co?"<span>· "+p.co+"</span>":"")+"</div><h2>"+p.t+"</h2>";
  h+="<h4>Project overview</h4><p>"+p.o+"</p>";
  if(p.pr)h+="<h4>Problem statement</h4><p>"+p.pr+"</p>";
  h+="<h4>Technology stack</h4><div class=\"tags\" style=\"margin-top:0\">"+p.tech.map(function(x){return "<span>"+x+"</span>"}).join("")+"</div>";
  h+="<h4>System architecture</h4>"+flow(p.ar)+(p.ar2?"<h4>Deployment architecture</h4>"+flow(p.ar2):"");
  h+="<h4>Key features</h4>"+li(p.fe)+"<h4>Implementation workflow</h4>"+li(p.wf,"ol")+"<h4>My technical contributions</h4><p>"+p.mc+"</p>";
  if(p.ch)h+="<h4>Technical challenges addressed</h4>"+li(p.ch);
  if(p.fu)h+="<h4>Planned and future improvements</h4>"+li(p.fu);
  if(p.n)h+="<h4>Notes</h4>"+p.n.map(function(x){return "<div class=\"pm-n\">"+x+"</div>"}).join("");
  h+="<div class=\"pb\">"+(p.live?"<a class=\"btn\" href=\""+p.live+"\" target=\"_blank\" rel=\"noopener\">Live Demo</a>":"")+"<a class=\"btn ghost\" href=\"https://github.com/Sanskar-novadule\" target=\"_blank\" rel=\"noopener\">GitHub profile</a></div>";
  pmb.innerHTML=h;pm.classList.add("open");document.body.classList.add("lock");pm.scrollTop=0;pmb.querySelector(".pm-x").focus();
}
function closeP(){pm.classList.remove("open");document.body.classList.remove("lock");if(last)last.focus()}
pg.addEventListener("click",function(e){var b=e.target.closest("button[data-id]");if(b)openP(b.dataset.id,b)});
pm.addEventListener("click",function(e){if(e.target===pm||e.target.closest(".pm-x"))closeP()});
addEventListener("keydown",function(e){if(e.key==="Escape"&&pm.classList.contains("open"))closeP()});
})();
</script>
'''

rep('</style>', CSS + '</style>')
rep('<a href="#work">Work</a>', '<a href="#work">Work</a><a href="#projects">Projects</a>')
rep('Sanskar Ajmera | Python and AI/ML Developer', 'Sanskar Ajmera | Python, AI/ML and Full Stack Developer', True)
rep('Python and AI/ML developer at Novadule Technologies, turning real-world data into models, assistants and automations that run in production.',
    'Python, AI/ML, Generative AI, Agentic AI and Full Stack developer at Novadule Technologies, turning real-world data into models, assistants and automations that run in production.')
rep("'AI that ships']", "'agentic AI workflows','full stack apps','AI that ships']")
rep('<section class="right" id="journey"', SECTION + '<section class="right" id="journey"')
# skills
rep('<span>RAG</span></div></div>', '<span>RAG</span><span>Agentic AI</span><span>NLP</span><span>Prompt engineering</span><span>Scikit-learn</span><span>Azure OpenAI</span><span>Google Gemini</span><span>Deep Learning (learning)</span></div></div>')
rep('<span>FastAPI</span><span>Laravel</span>', '<span>FastAPI</span><span>Flask</span><span>LangChain</span><span>Laravel</span>')
rep('<span>SQL</span><span>SQLAlchemy</span>', '<span>SQL</span><span>SQLAlchemy</span><span>PostgreSQL</span><span>MongoDB</span><span>SQL Server</span>')
rep('<span>Git</span><span>Docker</span><span>CI/CD</span>', '<span>Git</span><span>GitHub Actions</span><span>Docker</span><span>Kubernetes</span><span>Azure DevOps</span><span>CI/CD</span><span>Microsoft Azure</span>')
# journey
rep('<small>Current role</small><h3>Python and AI/ML Developer, Novadule Technologies</h3><p>Python apps, ML models, LLM and RAG assistants, FastAPI services and n8n automations.</p>',
    '<small>Jan 2025 – Present</small><h3>Python and AI/ML Developer, Novadule Technologies</h3><p>Enterprise AI apps with Python and FastAPI, chatbots using LangChain, Azure OpenAI and Google Gemini, RAG for document search, RESTful AI APIs, prompt engineering, and Docker deployments on Microsoft Azure.</p>')
rep('<small>Internship</small><h3>Intern, Good Deed Software Solution, Neemuch</h3><p>Hands-on web development with HTML, CSS, SQL and Laravel.</p>',
    '<small>Jul 2022 – Nov 2023</small><h3>Full Stack Developer (Internship), Good Deed Software Solution, Neemuch</h3><p>Backend services and enterprise apps, REST APIs, Python automation and data-processing utilities, third-party API integration and SQL optimisation, in Agile teams with Git and Azure DevOps.</p>')
rep('<h3>BCA, Gyanoday Institute of Management &amp; Technology</h3>', '<h3>BCA, Gyanoday Institute of Management &amp; Technology (Vikram University, Ujjain)</h3>')
# chatbot knowledge
rep('He does data work with Pandas, NumPy and Matplotlib.',
    'He does data work with Pandas, NumPy and Matplotlib. Projects: NovaHire privacy-policy RAG chatbot (FastAPI, LangChain, Gemini, FAISS); WhatsApp AI automation with n8n and Meta Cloud API; Customer Churn Prediction (in development, preprocessing done); E-Commerce Sales Analysis dashboard in Streamlit deployed on Windows Server; Mall Customer Segmentation; a real-time chat platform with React, SignalR and ASP.NET Core (core messaging done); SocietyM society management web app live at https://societym.vercel.app; Student Performance Prediction with neural networks (in progress). Always say clearly which projects are still in progress.')
rep("return'I can tell you about Sanskar\\u2019s skills",
    "if(/project|portfolio|built/.test(t))return'Projects include a privacy-policy RAG chatbot, WhatsApp AI automation, churn prediction, an e-commerce forecasting dashboard, a real-time chat platform and SocietyM. See the Projects section.';return'I can tell you about Sanskar\\u2019s skills")
rep('</body>', MODAL + '</body>')
open(p, "w", encoding="utf-8").write(s)
print("Done. Backup saved as index.backup.html")
