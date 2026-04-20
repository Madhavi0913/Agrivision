import os
from docx import Document
from docx.shared import Pt, Inches, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

doc = Document()

# Set Margins
sections = doc.sections
for section in sections:
    section.top_margin = Mm(25)
    section.bottom_margin = Mm(25)
    section.left_margin = Mm(38)
    section.right_margin = Mm(25)

# Set Default Font
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
paragraph_format = style.paragraph_format
paragraph_format.line_spacing = 1.5

def add_heading_1(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text.upper())
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.font.bold = True
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(24)

def add_heading_2(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text.title())
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.bold = True
    p.paragraph_format.space_after = Pt(12)

def add_heading_3(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text.capitalize())
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.bold = True
    p.paragraph_format.space_after = Pt(12)

def add_paragraph(text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

def add_placeholder(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.italic = True
    run.font.color.rgb = docx.shared.RGBColor(255, 0, 0) if hasattr(docx, 'shared') else None

# --- Add Content ---

add_heading_1("TABLE OF CONTENTS")
add_paragraph("Inner first page.......................................................................................(i)")
add_paragraph("PAC form...................................................................................................(ii)")
add_paragraph("Declaration.................................................................................................(iii)")
add_paragraph("Certificate..................................................................................................(iv)")
add_paragraph("Acknowledgement.....................................................................................(v)")
add_paragraph("Table of Contents......................................................................................(vi)")
doc.add_paragraph()
add_paragraph("1. INTRODUCTION")
add_paragraph("2. PROFILE OF THE PROBLEM. RATIONALE/SCOPE OF THE STUDY")
add_paragraph("    2.1. Problem Statement")
add_paragraph("    2.2. Rationale and Scope")
add_paragraph("3. EXISTING SYSTEM")
add_paragraph("    3.1. Introduction")
add_paragraph("    3.2. Existing Software")
add_paragraph("    3.3. DFD for Present System")
add_paragraph("    3.4. What's New in the System to be Developed")
add_paragraph("4. PROBLEM ANALYSIS")
add_paragraph("    4.1. Product Definition")
add_paragraph("    4.2. Feasibility Analysis")
add_paragraph("    4.3. Project Plan")
add_paragraph("5. SOFTWARE REQUIREMENT ANALYSIS")
add_paragraph("    5.1. Introduction")
add_paragraph("    5.2. General Description")
add_paragraph("    5.3. Specific Requirements")
add_paragraph("6. DESIGN")
add_paragraph("    6.1. System Design")
add_paragraph("    6.2. Design Notations")
add_paragraph("    6.3. Detailed Design")
add_paragraph("    6.4. Flowcharts")
add_paragraph("    6.5. Pseudo code")
add_paragraph("7. TESTING")
add_paragraph("    7.1. Functional Testing")
add_paragraph("    7.2. Structural Testing")
add_paragraph("    7.3. Levels of Testing")
add_paragraph("    7.4. Testing the Project")
add_paragraph("8. IMPLEMENTATION")
add_paragraph("    8.1. Implementation of the Project")
add_paragraph("    8.2. Conversion Plan")
add_paragraph("    8.3. Post-Implementation and Software Maintenance")
add_paragraph("9. PROJECT LEGACY")
add_paragraph("    9.1. Current Status of the Project")
add_paragraph("    9.2. Remaining Areas of Concern")
add_paragraph("    9.3. Technical and Managerial Lessons Learnt")
add_paragraph("10. USER MANUAL")
add_paragraph("11. SOURCE CODE OR SYSTEM SNAPSHOTS")
add_paragraph("12. BIBLIOGRAPHY")

doc.add_page_break()

add_heading_1("1. INTRODUCTION")
add_paragraph("Agriculture is the backbone of the global economy, yet it remains one of the most unpredictable industries due to its reliance on environmental factors, biological threats, and market volatility. Over the last decade, advancements in machine learning and data analytics have opened new possibilities for precision farming. However, most technological solutions available to farmers today are highly fragmented. A farmer might use one application for weather forecasting, another separate tool for disease identification, and rely on manual calculations or intuition for yield estimation and market pricing.")
add_paragraph("The Agrivision project was developed to bridge this gap by creating an integrated, enterprise-grade agricultural intelligence suite. Agrivision combines deep learning-based computer vision for real-time plant pathology diagnosis, geospatial analytics for localized historical weather retrieval, and predictive machine learning models for crop yield forecasting. By consolidating these features into a single, responsive web application, the system empowers farmers to make data-driven decisions that minimize risk, optimize resource allocation, and maximize financial returns.")

add_heading_1("2. PROFILE OF THE PROBLEM. RATIONALE/SCOPE OF THE STUDY")
add_heading_2("2.1. Problem Statement")
add_paragraph("Farmers frequently suffer massive financial losses due to late detection of crop diseases and an inability to accurately forecast yields based on changing climatic conditions. Furthermore, even when physical yields are adequate, a lack of real-time market price awareness can lead to poor financial planning. The core problem is the absence of a unified, proactive system that not only diagnoses immediate agricultural issues but also forecasts future outcomes and alerts farmers to regional threats.")

add_heading_2("2.2. Rationale and Scope")
add_paragraph("The rationale for this project is to leverage modern web technologies (React, FastAPI) and artificial intelligence (PyTorch, Scikit-Learn) to create an accessible tool for farmers. The scope of Agrivision includes:")
add_paragraph("• A Deep Learning Disease Scanner that analyzes leaf images to detect pathogens.")
add_paragraph("• A Yield Predictor that uses interactive GIS mapping to pull precise historical weather data and run Random Forest predictions.")
add_paragraph("• A Biological Surveillance System that acts as an 'Outbreak Radar', scanning recent system history to deploy real-time alerts if a localized disease outbreak is detected.")
add_paragraph("• Real-time integration of Minimum Support Prices (MSP) to translate physical yield predictions into actionable financial revenue estimates.")

add_heading_1("3. EXISTING SYSTEM")
add_heading_2("3.1. Introduction")
add_paragraph("Historically, farmers have relied on agricultural extension workers, traditional knowledge, or basic smartphone applications that serve a single purpose. The existing ecosystem forces users to manually aggregate data from different sources to make a holistic farm management decision.")

add_heading_2("3.2. Existing Software")
add_paragraph("Current software solutions typically fall into two categories:")
add_paragraph("1. Standalone Plant Disease Scanners (e.g., Plantix): These applications use computer vision to identify diseases but rarely offer integrated yield prediction or financial forecasting.")
add_paragraph("2. Macro-level Yield Predictors: These are usually government portals or enterprise dashboards that require complex manual data entry regarding soil types and historical weather, lacking an intuitive, map-based interface for the average user.")

add_heading_2("3.3. DFD for Present System")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("[PLACEHOLDER: Insert Data Flow Diagram (DFD) Level 0 and Level 1 here showing how a traditional system processes data. Show separate, disconnected inputs for weather, disease, and market prices without a central processing unit.]")
run.font.italic = True
run.font.color.rgb = getattr(getattr(__import__('docx'), 'shared'), 'RGBColor')(255, 0, 0)

add_heading_2("3.4. What's New in the System to be Developed")
add_paragraph("Agrivision introduces several novel features compared to existing systems:")
add_paragraph("• Unified Ecosystem: Disease scanning and yield prediction exist in the same environment, sharing a centralized database.")
add_paragraph("• Biological Outbreak Radar: The system mathematically monitors the database for high-frequency critical pathogens. If multiple users scan the same severe disease (e.g., Late Blight), the system automatically deploys a pulsing red alert banner to all users on the dashboard.")
add_paragraph("• Automated Weather Synchronization: Instead of manual entry, users drop a pin on an interactive map. The backend automatically reverse-geocodes the location and fetches historical seasonal weather averages via the Open-Meteo API.")
add_paragraph("• Dynamic Agronomy Recommendations: The engine mathematically adjusts the AI confidence intervals based on the crop type and generates specific farming recommendations.")

add_heading_1("4. PROBLEM ANALYSIS")
add_heading_2("4.1. Product Definition")
add_paragraph("Agrivision is a full-stack web application. The frontend is built with React.js, offering a highly responsive, glassmorphic user interface. The backend is powered by FastAPI (Python), utilizing MongoDB for user authentication and history tracking, and integrating pre-trained Machine Learning models (.pth and .pkl files) for inference.")

add_heading_2("4.2. Feasibility Analysis")
add_paragraph("• Technical Feasibility: Highly feasible. Python's robust ecosystem (PyTorch, Pandas, Scikit-learn) is perfectly suited for the backend AI processing, while React and Leaflet.js handle the complex frontend mapping and UI state.")
add_paragraph("• Operational Feasibility: The system is designed to be highly intuitive. Features like the map-click weather sync eliminate the need for users to understand complex meteorological data. The inclusion of multi-language support (Google Translate integration) ensures operability across diverse rural demographics.")
add_paragraph("• Economic Feasibility: The project utilizes open-source technologies (FastAPI, React, MongoDB Community) and free API tiers (Open-Meteo), making the development and operational costs extremely low.")

add_heading_2("4.3. Project Plan")
add_paragraph("The development was structured into iterative phases:")
add_paragraph("1. Backend ML Integration: Loading the MobileNetV2 disease model and Random Forest yield model into FastAPI endpoints.")
add_paragraph("2. Frontend Core: Building the React interface, routing, and connecting the APIs.")
add_paragraph("3. Database & Auth: Implementing MongoDB for secure user registration and personalized history tracking.")
add_paragraph("4. Advanced Features: Integrating the Leaflet map, building the Outbreak Radar aggregation pipeline, and fetching live market pricing.")

add_heading_1("5. SOFTWARE REQUIREMENT ANALYSIS")
add_heading_2("5.1. Introduction")
add_paragraph("This section outlines the specific hardware and software constraints necessary to run the Agrivision platform efficiently.")

add_heading_2("5.2. General Description")
add_paragraph("The application operates on a client-server architecture. The client runs in any modern web browser, while the server hosts the FastAPI application, the ML models, and communicates with the MongoDB database.")

add_heading_2("5.3. Specific Requirements")
add_paragraph("Software Requirements (Development & Deployment):")
add_paragraph("• Frontend: Node.js, Vite, React.js, React-Router-DOM, Axios, React-Leaflet.")
add_paragraph("• Backend: Python 3.9+, FastAPI, Uvicorn, PyTorch, Scikit-Learn, Pandas, PyMongo, passlib/bcrypt.")
add_paragraph("• Database: MongoDB (Local or Atlas).")
add_paragraph("Hardware Requirements (Server):")
add_paragraph("• Minimum 4GB RAM (8GB recommended to load PyTorch tensors smoothly).")
add_paragraph("• Multi-core CPU for handling concurrent prediction requests.")
add_paragraph("• Minimum 2GB free storage for housing the environment and serialized .pth/.pkl model files.")

add_heading_1("6. DESIGN")
add_heading_2("6.1. System Design")
add_paragraph("The system architecture follows a modern decoupled pattern. The React frontend handles all view logic, state management, and user interactions. It communicates via RESTful HTTP requests to the FastAPI backend. The backend acts as the controller, executing Python-based machine learning inference, querying third-party APIs (Open-Meteo), and reading/writing to the MongoDB data layer.")

add_heading_2("6.2. Design Notations")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("[PLACEHOLDER: Insert System Architecture Diagram here showing the flow between the React Frontend, FastAPI Backend, MongoDB Database, and the Open-Meteo API.]")
run.font.italic = True
run.font.color.rgb = getattr(getattr(__import__('docx'), 'shared'), 'RGBColor')(255, 0, 0)

add_heading_2("6.3. Detailed Design")
add_paragraph("The database consists of multiple collections:")
add_paragraph("• users: Stores user credentials (hashed passwords) and profiles.")
add_paragraph("• disease_history: Logs the user ID, date, predicted disease, and severity.")
add_paragraph("• yield_history: Logs the user ID, date, crop type, and predicted yield tonnage.")

add_heading_2("6.4. Flowcharts")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("[PLACEHOLDER: Insert Flowchart here illustrating the user journey from Login -> Selecting Disease Scanner/Yield Predictor -> API Request -> Result Output.]")
run.font.italic = True
run.font.color.rgb = getattr(getattr(__import__('docx'), 'shared'), 'RGBColor')(255, 0, 0)

add_heading_2("6.5. Pseudo code")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("[PLACEHOLDER: Insert Pseudo code snippet here for the Outbreak Radar logic. Example: querying MongoDB for critical severity diseases in the last 7 days, checking if the count > threshold, and returning the alert boolean.]")
run.font.italic = True
run.font.color.rgb = getattr(getattr(__import__('docx'), 'shared'), 'RGBColor')(255, 0, 0)


add_heading_1("7. TESTING")
add_heading_2("7.1. Functional Testing")
add_paragraph("Functional testing ensured that each API endpoint and UI component behaved exactly as expected. Tests included:")
add_paragraph("• Verifying the Disease Scanner correctly rejects non-image files.")
add_paragraph("• Ensuring the Yield Predictor computes the correct market revenue by multiplying the predicted yield by the selected crop's MSP.")
add_paragraph("• Validating the user registration flow prevents duplicate emails.")

add_heading_2("7.2. Structural Testing")
add_paragraph("Structural (White-box) testing was performed on the backend algorithms. This included verifying the matrix transformations within the PyTorch image pipeline to ensure the tensors matched the MobileNetV2 input shape requirements, and checking the Pandas DataFrame structures fed into the Random Forest pipeline.")

add_heading_2("7.3. Levels of Testing")
add_paragraph("• Unit Testing: Isolated testing of utility functions, such as the password hashing algorithm.")
add_paragraph("• Integration Testing: Testing the connection between the React frontend forms and the FastAPI backend endpoints.")
add_paragraph("• System Testing: End-to-end testing mimicking a real user logging in, placing a map pin, calculating yield, and viewing their personalized history.")

add_heading_2("7.4. Testing the Project")
add_paragraph("The Outbreak Radar was specifically stress-tested by injecting artificial disease records into the MongoDB database to observe if the React dashboard successfully triggered the flashing red UI alert banner. The GIS weather API was tested against various extreme lat/long coordinates to ensure proper error handling for invalid locations.")

add_heading_1("8. IMPLEMENTATION")
add_heading_2("8.1. Implementation of the Project")
add_paragraph("The project was implemented using a modular approach. The backend ML models were serialized and loaded into memory only once during the FastAPI application startup to prevent cold-start latency. On the frontend, a comprehensive CSS design system was built utilizing glassmorphism and edge-to-edge layouts (1600px max-width) to provide a premium, enterprise feel.")

add_heading_2("8.2. Conversion Plan")
add_paragraph("Deployment involves containerizing the backend and frontend components. The database can be migrated from a local MongoDB instance to MongoDB Atlas for cloud accessibility. The frontend application is built into static files using Vite and can be hosted on platforms like Vercel or Netlify, while the backend can be deployed on a dedicated VPS or Heroku.")

add_heading_2("8.3. Post-Implementation and Software Maintenance")
add_paragraph("Future maintenance will primarily involve retraining the machine learning models with newer datasets to prevent model drift. Additionally, the daily market value dictionary hardcoded in the backend will eventually need to be connected to a live financial API to ensure the MSP rates remain perfectly accurate year over year.")

add_heading_1("9. PROJECT LEGACY")
add_heading_2("9.1. Current Status of the Project")
add_paragraph("The project is currently fully functional and stable. All core modules—User Authentication, Deep Learning Disease Scanning, GIS Yield Prediction, and the Outbreak Radar—are actively communicating and executing without errors. Multi-language support is successfully integrated, making the UI accessible to a wider demographic.")

add_heading_2("9.2. Remaining Areas of Concern")
add_paragraph("While the system is robust, processing high-resolution images concurrently could spike server memory usage. A queueing system (like Celery) might be required if the platform scales to thousands of active users. Furthermore, the yield prediction model currently relies on historical seasonal averages; integrating live, forward-looking weather forecasts would improve accuracy.")

add_heading_2("9.3. Technical and Managerial Lessons Learnt")
add_paragraph("Technically, integrating synchronous ML models into an asynchronous web framework (FastAPI) required careful architecture to prevent blocking the event loop. Managerially, breaking the massive scope into distinct phases (ML first, API second, UI third, Auth last) proved essential for maintaining steady progress and avoiding integration nightmares.")

add_heading_1("10. USER MANUAL")
add_paragraph("Getting Started:")
add_paragraph("1. Navigate to the Agrivision platform. You will be greeted by the Login screen.")
add_paragraph("2. If you are a new user, click 'Create an Account' and register with your Name, Email, and Password.")
add_paragraph("3. Upon login, you will arrive at the Dashboard where you can monitor any active regional disease outbreaks.")
add_paragraph("Using the Disease Scanner:")
add_paragraph("1. Click on 'Disease Scanner' in the top navigation bar.")
add_paragraph("2. Drag and drop an image of a leaf into the designated box, or click to browse your files.")
add_paragraph("3. Click 'Analyze Pathology'. The system will process the image and display the disease name, severity, confidence score, and recommended organic/chemical treatments.")
add_paragraph("4. You can click 'Export PDF' to save the report locally.")
add_paragraph("Using the Yield Predictor:")
add_paragraph("1. Click on 'Yield Predictor' in the navigation bar.")
add_paragraph("2. Use the 'Interactive Map' option to drop a pin precisely on your farm's location.")
add_paragraph("3. Click 'Pull Climate Data' to automatically fetch your region's historical weather.")
add_paragraph("4. Select your Crop Type and Farm Area.")
add_paragraph("5. Click 'Compute Enterprise Forecast' to view your physical yield and expected financial revenue.")
add_paragraph("6. Scroll down to view dynamic recommendations tailored to your crop, and check the Live Daily Market Value section to see standard pricing.")

add_heading_1("11. SOURCE CODE OR SYSTEM SNAPSHOTS")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("[PLACEHOLDER: Insert Screenshots of the Application here. Recommended screenshots include:\n1. The Login / Register Interface.\n2. The main Dashboard showing the pulsing red Biological Threat Alert banner.\n3. The Disease Scanner displaying a processed result and treatment plan.\n4. The Yield Predictor showing the map, financial results, and the live market pricing card.]")
run.font.italic = True
run.font.color.rgb = getattr(getattr(__import__('docx'), 'shared'), 'RGBColor')(255, 0, 0)

add_heading_1("12. BIBLIOGRAPHY")
add_paragraph("1. Howard, A. G., et al. (2017). 'MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications.' arXiv preprint arXiv:1704.04861.")
add_paragraph("2. Breiman, L. (2001). 'Random Forests.' Machine Learning, 45(1), 5-32.")
add_paragraph("3. FastAPI Documentation. (n.d.). Retrieved from https://fastapi.tiangolo.com/")
add_paragraph("4. React Documentation. (n.d.). Retrieved from https://reactjs.org/")
add_paragraph("5. Open-Meteo Historical Weather API. (n.d.). Retrieved from https://open-meteo.com/")

doc.save("Agrivision_Capstone_Report_V2.docx")
print("Saved Agrivision_Capstone_Report_V2.docx successfully.")
