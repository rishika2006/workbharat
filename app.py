import os
import streamlit as st
from settings import BASE_DIR, DATA_DIR
from django.conf import settings
from datetime import datetime
import json

# Configure Django settings before importing models
if not settings.configured:
    settings.configure(
        BASE_DIR=BASE_DIR,
        DATA_DIR=DATA_DIR
    )

from jobs.models import Job, Rating
from jobplatform.utils.json_storage import JsonStorage

# Initialize storages
user_storage = JsonStorage('users.json')
profile_storage = JsonStorage('profiles.json')

def init_session_state():
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'user_type' not in st.session_state:
        st.session_state.user_type = None
    if 'user_id' not in st.session_state:
        st.session_state.user_id = None
    if 'page' not in st.session_state:
        st.session_state.page = 'home'

def set_page(page_name):
    st.session_state.page = page_name

def create_navbar():
    # Add custom CSS for the navbar
    st.markdown("""
        <style>
        .navbar {
            background-color: green;
            padding: 1rem;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            margin-bottom: 2rem;
        }
        .nav-button {
            background-color: #f8f9fa;
            border: none;
            padding: 0.5rem 1rem;
            border-radius: 5px;
            margin: 0 0.2rem;
            cursor: pointer;
        }
        .nav-button:hover {
            background-color: #e9ecef;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="navbar">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns([2,4,4,2])
    
    with col1:
        st.button("🏠 Home", on_click=set_page, args=('home',), use_container_width=True)
    
    with col2:
        if st.session_state.logged_in:
            st.button("👤 Profile", on_click=set_page, args=('profile',), use_container_width=True)
            st.button("💼 Jobs", on_click=set_page, args=('jobs',), use_container_width=True)
            if st.session_state.user_type == 'employer':
                st.button("👥 Workers", on_click=set_page, args=('workers',), use_container_width=True)
    
    with col3:
        if st.session_state.logged_in:
            if st.session_state.user_type == 'employer':
                st.button("📝 Post Job", on_click=set_page, args=('create_job',), use_container_width=True)
            st.button("📋 Applications", on_click=set_page, args=('applications',), use_container_width=True)
    
    with col4:
        if not st.session_state.logged_in:
            st.button("Register", on_click=set_page, args=('register',), use_container_width=True)
            st.button("Login", on_click=set_page, args=('login',), use_container_width=True)
        else:
            st.button("Logout", on_click=logout, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def home_page():
    # Custom CSS for styling
    st.markdown("""
        <style>
        .main {
            background-color: #9A8873;
        }
        .block-container {
            padding: 2rem;
        }
        .feature-card {
            background-color: pink;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            margin-bottom: 1rem;
            border-left: 4px solid #1f77b4;
        }
        .stat-card {
            background-color:pink;
            padding: 1rem;
            border-radius: 8px;
            text-align: center;
            margin: 0.5rem 0;
        }
        .welcome-section {
            background-color: pink;
            padding: 2rem;
            border-radius: 10px;
            margin-bottom: 2rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            text-align: center;
        }
        .section-title {
            color: #1f77b4;
            margin-bottom: 1rem;
        }
        </style>
    """, unsafe_allow_html=True)

    # Welcome Section
    if 'logged_in' in st.session_state and st.session_state.logged_in:
        user_type = "Worker" if st.session_state.user_type == "worker" else "Employer"
        st.markdown(f"""
            <div class="welcome-section">
                <h1>Welcome back, {user_type}!</h1>
                <p>Find your next opportunity or talent on our platform.</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="welcome-section">
                <h1>Welcome to SkillMatch</h1>
                <p>Connect with skilled workers and find great job opportunities.</p>
            </div>
        """, unsafe_allow_html=True)

    # Platform Statistics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="stat-card">
                <h3>Active Jobs</h3>
                <h2>50+</h2>
                <p>Open Positions</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="stat-card">
                <h3>Skilled Workers</h3>
                <h2>100+</h2>
                <p>Professional Workers</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="stat-card">
                <h3>Success Rate</h3>
                <h2>95%</h2>
                <p>Job Completion</p>
            </div>
        """, unsafe_allow_html=True)

    # Features Section
    st.markdown("<h2 class='section-title'>Platform Features</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class="feature-card">
                <h3>For Workers</h3>
                <ul>
                    <li>Find jobs matching your skills</li>
                    <li>Flexible work opportunities</li>
                    <li>Build your professional profile</li>
                    <li>Get rated for your work</li>
                    <li>Connect with top employers</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="feature-card">
                <h3>How It Works</h3>
                <ol>
                    <li>Create your profile</li>
                    <li>Browse available jobs</li>
                    <li>Apply with one click</li>
                    <li>Complete work and get paid</li>
                    <li>Build your reputation</li>
                </ol>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card">
                <h3>For Employers</h3>
                <ul>
                    <li>Post jobs easily</li>
                    <li>Find skilled workers</li>
                    <li>Review applications</li>
                    <li>Rate worker performance</li>
                    <li>Build trusted relationships</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="feature-card">
                <h3>Popular Categories</h3>
                <ul>
                    <li>Electricians</li>
                    <li>Plumbers</li>
                    <li>Carpenters</li>
                    <li>Painters</li>
                    <li>Construction Workers</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

    # Call to Action
    if not st.session_state.get('logged_in', False):
        st.markdown("""
            <div style="text-align: center; margin-top: 2rem;">
                <h2>Ready to Get Started?</h2>
                <p>Join our platform today and connect with opportunities!</p>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([2,1,2])
        with col2:
            if st.button("Register Now", use_container_width=True):
                set_page('register')

def settings_page():
    st.title("Profile Settings")
    
    # Get current user's profile
    profiles = profile_storage.read_all()
    profile = next((p for p in profiles if p['user_id'] == st.session_state.user_id), None)
    
    if not profile:
        profile = {
            'user_id': st.session_state.user_id,
            'visibility': 'public',
            'notifications': True
        }
    
    # Profile Visibility Settings
    st.subheader("Profile Visibility")
    visibility = st.radio(
        "Who can see your profile?",
        options=['Public', 'Only Employers'],
        index=0 if profile['visibility'] == 'public' else 1
    )
    
    # Notification Settings
    st.subheader("Notification Settings")
    notifications = st.checkbox("Receive job alerts", value=profile.get('notifications', True))
    
    if st.button("Save Settings"):
        profile['visibility'] = visibility.lower()
        profile['notifications'] = notifications
        
        if 'id' not in profile:
            profile_storage.add_item(profile)
        else:
            # Update existing profile
            profiles = profile_storage.read_all()
            for i, p in enumerate(profiles):
                if p['id'] == profile['id']:
                    profiles[i] = profile
                    break
            profile_storage.write_all(profiles)
        
        st.success("Settings saved successfully!")

def logout():
    st.session_state.logged_in = False
    st.session_state.user_type = None
    st.session_state.user_id = None
    st.session_state.page = 'home'
    st.rerun()

def register_page():
    st.markdown("""
        <style>
        .register-container {
            max-width: 500px;
            margin: 0 auto;
            padding: 2rem;
            background-color: #f8f9fa;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .register-title {
            text-align: center;
            color: #1f77b4;
            margin-bottom: 2rem;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<h1 class="register-title">Create an Account</h1>', unsafe_allow_html=True)

    with st.form("register_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            first_name = st.text_input("First Name")
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
        
        with col2:
            last_name = st.text_input("Last Name")
            user_type = st.selectbox("I am a", ["Worker", "Employer"])
            confirm_password = st.text_input("Confirm Password", type="password")

        # Additional fields for workers only
        if user_type == "Worker":
            trade_skills = st.multiselect(
                "Trade Skills",
                [
                    "Electrician",
                    "Plumber",
                    "Carpenter",
                    "Mason",
                    "Painter",
                    "HVAC Technician",
                    "Welder",
                    "Auto Mechanic",
                    "Landscaper",
                    "Roofer",
                    "Construction Worker",
                    "Tile Setter",
                    "Drywall Installer",
                    "Appliance Repair",
                    "Locksmith",
                    "Glass Installer",
                    "Heavy Equipment Operator",
                    "Flooring Installer",
                    "Security System Installer",
                    "Solar Panel Installer"
                ]
            )
            experience = st.slider("Years of Experience", 0, 30, 0)
            service_area = st.text_input("Service Area (City/Region)")

        submit = st.form_submit_button("Register")

        if submit:
            if not all([first_name, last_name, email, password, confirm_password]):
                st.error("Please fill in all required fields.")
            elif password != confirm_password:
                st.error("Passwords do not match!")
            else:
                # Check if email already exists
                existing_users = user_storage.read_all()
                if any(user['email'] == email for user in existing_users):
                    st.error("Email already registered!")
                else:
                    # Create user data
                    user_data = {
                        "first_name": first_name,
                        "last_name": last_name,
                        "email": email,
                        "password": password,
                        "user_type": user_type.lower()
                    }

                    # Add worker-specific data
                    if user_type == "Worker":
                        user_data.update({
                            "trade_skills": trade_skills,
                            "experience": experience,
                            "service_area": service_area,
                            "availability_status": "Available",  # Default status
                            "last_status_update": str(datetime.now())
                        })

                    # Save user
                    user_id = user_storage.add_item(user_data)
                    
                    # Create initial profile settings
                    profile_data = {
                        "user_id": user_id,
                        "visibility": "public",
                        "notifications": True
                    }
                    profile_storage.add_item(profile_data)

                    st.success("Registration successful! Please login.")
                    set_page('login')

def login_page():
    st.markdown("""
        <style>
        .login-container {
            max-width: 400px;
            margin: 0 auto;
            padding: 2rem;
            background-color: #f8f9fa;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .login-title {
            text-align: center;
            color: #1f77b4;
            margin-bottom: 2rem;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<h1 class="login-title">Welcome Back</h1>', unsafe_allow_html=True)

    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

        if submit:
            if not email or not password:
                st.error("Please enter both email and password.")
            else:
                users = user_storage.read_all()
                user = next((u for u in users if u['email'] == email and u['password'] == password), None)
                
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user_type = user['user_type']
                    st.session_state.user_id = user['id']
                    st.success("Login successful!")
                    set_page('home')
                    st.rerun()
                else:
                    st.error("Invalid email or password!")

    # Add "Register" link below the form
    st.markdown("""
        <div style='text-align: center; margin-top: 1rem;'>
            Don't have an account? 
        </div>
    """, unsafe_allow_html=True)
    if st.button("Create an Account"):
        set_page('register')

def profile_page():
    st.markdown("""
        <style>
        .profile-container {
            background-color: #f8f9fa;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin-bottom: 2rem;
        }
        .profile-header {
            text-align: center;
            margin-bottom: 2rem;
        }
        .profile-section {
            margin-bottom: 1.5rem;
        }
        .skill-tag {
            background-color: #1f77b4;
            color: white;
            padding: 0.3rem 0.8rem;
            border-radius: 15px;
            margin: 0.2rem;
            display: inline-block;
        }
        .status-available {
            color: #28a745;
            font-weight: bold;
        }
        .status-busy {
            color: #dc3545;
            font-weight: bold;
        }
        </style>
    """, unsafe_allow_html=True)

    # Get user data
    users = user_storage.read_all()
    user = next((u for u in users if u.get('id') == st.session_state.user_id), None)
    
    if not user:
        st.error("User not found!")
        return

    # Get profile settings
    profiles = profile_storage.read_all()
    profile = next((p for p in profiles if p.get('user_id') == st.session_state.user_id), None)

    # Profile Header
    st.markdown(f"""
        <div class="profile-header">
            <h1>{user.get('first_name', 'User')} {user.get('last_name', '')}</h1>
            <p>{user.get('email', 'No email provided')}</p>
        </div>
    """, unsafe_allow_html=True)

    # Profile Content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="profile-container">', unsafe_allow_html=True)
        
        if user.get('user_type') == 'worker':
            # Worker Profile
            # Availability Status Section
            st.subheader("Availability Status")
            current_status = user.get('availability_status', 'Available')
            last_update = user.get('last_status_update', 'Never')
            
            new_status = st.selectbox(
                "Current Status",
                ["Available", "Busy", "Available Next Week", "On Leave", "Emergency Only"],
                index=["Available", "Busy", "Available Next Week", "On Leave", "Emergency Only"].index(current_status)
            )
            
            status_note = st.text_area("Status Note (optional)", 
                                     value=user.get('status_note', ''),
                                     help="Add additional details about your availability")
            
            if st.button("Update Status"):
                user['availability_status'] = new_status
                user['status_note'] = status_note
                user['last_status_update'] = str(datetime.now())
                
                # Save updated user data
                for i, u in enumerate(users):
                    if u.get('id') == user.get('id'):
                        users[i] = user
                        break
                user_storage.write_all(users)
                st.success("Status updated successfully!")
                st.rerun()
            
            st.markdown(f"Last Updated: {last_update}")
            
            # Trade Skills Section
            st.subheader("Trade Skills")
            if 'trade_skills' in user and user['trade_skills']:
                skills_html = ' '.join([f'<span class="skill-tag">{skill}</span>' for skill in user['trade_skills']])
                st.markdown(skills_html, unsafe_allow_html=True)
            else:
                st.info("No skills listed yet")
            
            st.subheader("Experience")
            st.write(f"{user.get('experience', 0)} years")
            
            st.subheader("Service Area")
            st.write(user.get('service_area', 'Not specified'))

        else:
            # Employer Profile
            st.subheader("Company Profile")
            st.write(f"Account Type: Employer")
            st.write(f"Name: {user.get('first_name', 'User')} {user.get('last_name', '')}")
            st.write(f"Email: {user.get('email', 'No email provided')}")

        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        # Profile Settings Summary
        st.markdown('<div class="profile-container">', unsafe_allow_html=True)
        st.subheader("Profile Settings")
        if profile:
            st.write(f"Profile Visibility: {profile.get('visibility', 'Public').title()}")
            st.write(f"Job Notifications: {'Enabled' if profile.get('notifications', True) else 'Disabled'}")
        
        if st.button("Edit Settings"):
            set_page('settings')
        st.markdown('</div>', unsafe_allow_html=True)

        # Quick Actions
        st.markdown('<div class="profile-container">', unsafe_allow_html=True)
        st.subheader("Quick Actions")
        if user.get('user_type') == 'worker':
            if st.button("Browse Jobs"):
                set_page('jobs')
        else:
            if st.button("Post New Job"):
                set_page('create_job')
        st.markdown('</div>', unsafe_allow_html=True)

def create_job_page():
    st.title("Post a New Job")
    
    with st.form("job_form"):
        title = st.text_input("Job Title")
        description = st.text_area("Job Description")
        salary = st.number_input("Salary ($)", min_value=0)
        location = st.text_input("Job Location")
        
        # Add deadline and timeline fields
        col1, col2 = st.columns(2)
        with col1:
            posting_date = datetime.now().date()
            st.write(f"**Posting Date:** {posting_date}")
            deadline = st.date_input(
                "Application Deadline",
                min_value=datetime.now().date(),
                help="Last date to accept applications"
            )
        with col2:
            start_date = st.date_input(
                "Job Start Date",
                min_value=datetime.now().date(),
                help="When should the work begin?"
            )
            duration = st.selectbox(
                "Job Duration",
                ["One-time", "1-3 days", "1 week", "2 weeks", "1 month", "Long-term"]
            )
        
        required_skills = st.multiselect(
            "Required Skills",
            [
                "Electrician", "Plumber", "Carpenter", "Mason", "Painter",
                "HVAC Technician", "Welder", "Auto Mechanic", "Landscaper",
                "Roofer", "Construction Worker", "Tile Setter", "Drywall Installer"
            ]
        )
        
        submit = st.form_submit_button("Post Job")
        
        if submit:
            if not all([title, description, salary, location, required_skills, deadline]):
                st.error("Please fill in all required fields.")
            else:
                job_data = {
                    "title": title,
                    "description": description,
                    "salary": salary,
                    "location": location,
                    "required_skills": required_skills,
                    "duration": duration,
                    "employer_id": st.session_state.user_id,
                    "status": "open",
                    "posting_date": str(posting_date),
                    "deadline": str(deadline),
                    "start_date": str(start_date),
                    "applications": [],
                    "is_expired": False
                }
                
                Job.create_job(job_data)
                st.success("Job posted successfully!")
                set_page('jobs')

def search_jobs_page():
    st.title("Search Jobs")
    
    # Search filters
    col1, col2 = st.columns(2)
    with col1:
        search_query = st.text_input("Search by title or description")
        location_filter = st.text_input("Location")
    with col2:
        skill_filter = st.multiselect(
            "Skills",
            [
                "Electrician", "Plumber", "Carpenter", "Mason", "Painter",
                "HVAC Technician", "Welder", "Auto Mechanic", "Landscaper",
                "Roofer", "Construction Worker", "Tile Setter", "Drywall Installer"
            ]
        )
        duration_filter = st.multiselect(
            "Duration",
            ["One-time", "1-3 days", "1 week", "2 weeks", "1 month", "Long-term"]
        )

    # Get all jobs and filter out expired ones
    jobs = Job.get_all_jobs()
    current_date = datetime.now().date()
    
    # Update job status based on deadline
    active_jobs = []
    for job in jobs:
        # Skip jobs without deadline
        if 'deadline' not in job:
            continue
            
        try:
            deadline_date = datetime.strptime(job['deadline'], '%Y-%m-%d').date()
            job['is_expired'] = current_date > deadline_date
            if job['is_expired'] and job.get('status') == 'open':
                job['status'] = 'closed'
            
            if not job['is_expired']:
                active_jobs.append(job)
        except (ValueError, TypeError):
            # Skip jobs with invalid deadline format
            continue
    
    # Apply other filters
    if search_query:
        active_jobs = [j for j in active_jobs if search_query.lower() in j.get('title', '').lower() or 
                      search_query.lower() in j.get('description', '').lower()]
    if location_filter:
        active_jobs = [j for j in active_jobs if location_filter.lower() in j.get('location', '').lower()]
    if skill_filter:
        active_jobs = [j for j in active_jobs if any(skill in j.get('required_skills', []) for skill in skill_filter)]
    if duration_filter:
        active_jobs = [j for j in active_jobs if j.get('duration') in duration_filter]

    # Display jobs
    st.subheader(f"Found {len(active_jobs)} Active Jobs")
    for job in active_jobs:
        deadline_date = datetime.strptime(job['deadline'], '%Y-%m-%d').date()
        days_left = (deadline_date - current_date).days
        
        with st.expander(f"{job.get('title', 'Untitled')} - {job.get('location', 'No location specified')}"):
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.write(f"**Description:** {job.get('description', 'No description available')}")
                st.write(f"**Salary:** ${job.get('salary', 'Not specified')}")
                st.write(f"**Duration:** {job.get('duration', 'Not specified')}")
                st.write(f"**Start Date:** {job.get('start_date', 'Not specified')}")
                
                # Display deadline with urgency indicator
                if days_left <= 3:
                    st.error(f"**Application Deadline:** {job['deadline']} ({days_left} days left!)")
                elif days_left <= 7:
                    st.warning(f"**Application Deadline:** {job['deadline']} ({days_left} days left)")
                else:
                    st.info(f"**Application Deadline:** {job['deadline']} ({days_left} days left)")
                
                st.write("**Required Skills:**")
                for skill in job.get('required_skills', []):
                    st.write(f"- {skill}")
            
            with col2:
                if 'logged_in' in st.session_state and st.session_state.logged_in:
                    if st.session_state.user_type == 'worker':
                        already_applied = any(
                            app.get('worker_id') == st.session_state.user_id 
                            for app in job.get('applications', [])
                        )
                        
                        if already_applied:
                            st.info("Already Applied")
                        else:
                            if st.button("Apply Now", key=f"apply_{job.get('id')}"):
                                show_application_form(job)
                    else:
                        st.info("Employers cannot apply for jobs")
                else:
                    st.warning("Please login as a worker to apply")
                    if st.button("Login to Apply", key=f"login_{job.get('id')}"):
                        set_page('login')

def show_application_form(job):
    st.markdown("### Apply for Job")
    st.markdown(f"**Job Title:** {job.get('title', 'Untitled')}")
    
    with st.form(key=f"application_form_{job.get('id')}"):
        # Get worker's profile
        users = user_storage.read_all()
        worker = next((u for u in users if u['id'] == st.session_state.user_id), None)
        
        # Pre-fill form with worker's information
        st.write("**Your Information**")
        name = st.text_input("Full Name", 
                            value=f"{worker.get('first_name', '')} {worker.get('last_name', '')}", 
                            disabled=True)
        email = st.text_input("Email", value=worker.get('email', ''), disabled=True)
        
        # Experience and skills
        st.write("**Your Qualifications**")
        experience = st.number_input("Years of Experience", 
                                   value=worker.get('experience', 0),
                                   min_value=0)
        
        available_skills = [
            "Electrician", "Plumber", "Carpenter", "Mason", "Painter",
            "HVAC Technician", "Welder", "Auto Mechanic", "Landscaper",
            "Roofer", "Construction Worker", "Tile Setter", "Drywall Installer"
        ]
        skills = st.multiselect("Relevant Skills", 
                               available_skills,
                               default=worker.get('trade_skills', []))
        
        # Cover Letter / Additional Information
        cover_letter = st.text_area("Why are you a good fit for this job?", 
                                   help="Explain why you're interested in this position and what makes you qualified.")
        
        # Availability
        st.write("**Availability**")
        start_date = st.date_input("When can you start?")
        availability_type = st.multiselect("Availability Type",
                                         ["Full-time", "Part-time", "Weekends", "Flexible"])
        
        submit_application = st.form_submit_button("Submit Application")
        
        if submit_application:
            if not cover_letter:
                st.error("Please provide a cover letter explaining why you're a good fit for this job.")
                return
            
            if not skills:
                st.error("Please select at least one relevant skill.")
                return
            
            if not availability_type:
                st.error("Please select your availability type.")
                return
            
            # Create application data
            application = {
                "worker_id": st.session_state.user_id,
                "worker_name": f"{worker.get('first_name', '')} {worker.get('last_name', '')}",
                "worker_email": worker.get('email', ''),
                "status": "pending",
                "applied_date": str(datetime.now()),
                "experience": experience,
                "skills": skills,
                "cover_letter": cover_letter,
                "start_date": str(start_date),
                "availability_type": availability_type,
                "notifications": []  # Add notifications array
            }
            
            # Add application to job
            jobs = Job.get_all_jobs()
            for i, j in enumerate(jobs):
                if j['id'] == job['id']:
                    if 'applications' not in j:
                        j['applications'] = []
                    j['applications'].append(application)
                    jobs[i] = j
                    
                    # Add notification for employer
                    add_notification(
                        j.get('employer_id'),
                        f"New application received from {worker.get('first_name')} {worker.get('last_name')} for {j.get('title')}",
                        'application'
                    )
                    break
            
            Job.storage.write_all(jobs)
            st.success("Application submitted successfully!")
            st.rerun()

def view_applications_page():
    st.title("Job Applications")
    
    if st.session_state.user_type == 'employer':
        # Create tabs for different application statuses
        tabs = st.tabs(["Pending", "Accepted", "Completed"])
        
        jobs = [j for j in Job.get_all_jobs() if j.get('employer_id') == st.session_state.user_id]
        
        # Pending Applications Tab
        with tabs[0]:
            st.subheader("Pending Applications")
            for job in jobs:
                pending_apps = [app for app in job.get('applications', []) 
                              if app.get('status') == 'pending']
                if pending_apps:
                    st.write(f"**Job:** {job.get('title')}")
                    for app in pending_apps:
                        worker = next((u for u in user_storage.read_all() 
                                     if u['id'] == app.get('worker_id')), None)
                        if worker:
                            with st.expander(f"{worker.get('first_name', '')} {worker.get('last_name', '')}"):
                                col1, col2 = st.columns([3,1])
                                with col1:
                                    st.write(f"**Applied:** {app.get('applied_date')}")
                                    st.write(f"**Experience:** {app.get('experience')} years")
                                    st.write(f"**Skills:** {', '.join(app.get('skills', []))}")
                                with col2:
                                    if st.button("Accept", key=f"accept_{job['id']}_{worker['id']}"):
                                        update_application_status(job['id'], worker['id'], 'accepted')
                                    if st.button("Reject", key=f"reject_{job['id']}_{worker['id']}"):
                                        update_application_status(job['id'], worker['id'], 'rejected')
        
        # Accepted Applications Tab
        with tabs[1]:
            st.subheader("Accepted Applications")
            for job in jobs:
                accepted_apps = [app for app in job.get('applications', []) 
                               if app.get('status') == 'accepted']
                if accepted_apps:
                    st.write(f"**Job:** {job.get('title')}")
                    for app in accepted_apps:
                        worker = next((u for u in user_storage.read_all() 
                                     if u['id'] == app.get('worker_id')), None)
                        if worker:
                            with st.expander(f"{worker.get('first_name', '')} {worker.get('last_name', '')}"):
                                st.write(f"**Accepted on:** {app.get('updated_date')}")
                                if st.button("Mark as Completed", 
                                           key=f"complete_{job['id']}_{worker['id']}"):
                                    update_application_status(job['id'], worker['id'], 'completed')
        
        # Completed Applications Tab
        with tabs[2]:
            st.subheader("Completed Jobs")
            for job in jobs:
                completed_apps = [app for app in job.get('applications', []) 
                                if app.get('status') == 'completed']
                if completed_apps:
                    st.write(f"**Job:** {job.get('title')}")
                    for app in completed_apps:
                        worker = next((u for u in user_storage.read_all() 
                                     if u['id'] == app.get('worker_id')), None)
                        if worker:
                            with st.expander(f"{worker.get('first_name', '')} {worker.get('last_name', '')}"):
                                st.write(f"**Completed on:** {app.get('updated_date')}")
                                # Check if employer has already rated this worker for this job
                                already_rated = any(
                                    r.get('employer_id') == st.session_state.user_id and 
                                    r.get('job_id') == job['id'] 
                                    for r in worker.get('reviews', [])
                                )
                                if not already_rated:
                                    if st.button("Rate Worker", 
                                               key=f"rate_{job['id']}_{worker['id']}"):
                                        rate_worker(worker['id'], job['id'])
                                else:
                                    st.info("You have already rated this worker")
    
    else:  # Worker view
        # Create tabs for different application statuses
        tabs = st.tabs(["Active Applications", "Completed Jobs"])
        
        jobs = Job.get_all_jobs()
        my_applications = [
            (job, app) for job in jobs 
            for app in job.get('applications', []) 
            if app.get('worker_id') == st.session_state.user_id
        ]
        
        # Active Applications Tab
        with tabs[0]:
            st.subheader("Your Active Applications")
            active_apps = [(j, a) for j, a in my_applications 
                          if a.get('status') in ['pending', 'accepted']]
            
            if not active_apps:
                st.info("No active applications")
            
            for job, app in active_apps:
                status_color = 'blue' if app.get('status') == 'pending' else 'green'
                with st.expander(
                    f"{job.get('title')} - :{status_color}[{app.get('status', '').upper()}]"
                ):
                    st.write(f"**Applied:** {app.get('applied_date')}")
                    st.write(f"**Status:** {app.get('status', '').title()}")
                    if app.get('status') == 'accepted':
                        st.write(f"**Accepted on:** {app.get('updated_date')}")
        
        # Completed Jobs Tab
        with tabs[1]:
            st.subheader("Your Completed Jobs")
            completed_apps = [(j, a) for j, a in my_applications 
                            if a.get('status') == 'completed']
            
            if not completed_apps:
                st.info("No completed jobs")
            
            for job, app in completed_apps:
                with st.expander(f"{job.get('title')} - Completed"):
                    st.write(f"**Completed on:** {app.get('updated_date')}")
                    employer = next((u for u in user_storage.read_all() 
                                   if u['id'] == job.get('employer_id')), None)
                    if employer:
                        # Check if worker has already rated this employer for this job
                        already_rated = any(
                            r.get('worker_id') == st.session_state.user_id and 
                            r.get('job_id') == job['id'] 
                            for r in employer.get('reviews', [])
                        )
                        if not already_rated:
                            if st.button("Rate Employer", 
                                       key=f"rate_{job['id']}_{employer['id']}"):
                                rate_employer(employer['id'], job['id'])
                        else:
                            st.info("You have already rated this employer")

def update_application_status(job_id, worker_id, new_status):
    jobs = Job.get_all_jobs()
    for job in jobs:
        if job['id'] == job_id:
            for app in job['applications']:
                if app['worker_id'] == worker_id:
                    app['status'] = new_status
                    app['updated_date'] = str(datetime.now())
                    break
            break
    
    Job.storage.write_all(jobs)
    st.success(f"Application {new_status}!")
    st.rerun()

def add_notification(user_id, message, notification_type):
    """Add a notification for a user"""
    notifications = get_notifications()
    notifications.append({
        'user_id': user_id,
        'message': message,
        'type': notification_type,
        'timestamp': str(datetime.now()),
        'read': False
    })
    save_notifications(notifications)

def get_user_notifications(user_id):
    """Get notifications for a specific user"""
    notifications = get_notifications()
    return [n for n in notifications if n['user_id'] == user_id and not n['read']]

def get_notifications():
    """Get all notifications"""
    if not os.path.exists('notifications.json'):
        return []
    with open('notifications.json', 'r') as f:
        return json.load(f)

def save_notifications(notifications):
    """Save notifications to file"""
    with open('notifications.json', 'w') as f:
        json.dump(notifications, f)

def mark_notifications_read(user_id):
    """Mark all notifications as read for a user"""
    notifications = get_notifications()
    for notif in notifications:
        if notif['user_id'] == user_id:
            notif['read'] = True
    save_notifications(notifications)

def update_job_statuses():
    jobs = Job.get_all_jobs()
    current_date = datetime.now().date()
    updated = False
    
    for job in jobs:
        if 'deadline' not in job:
            continue
            
        try:
            deadline_date = datetime.strptime(job['deadline'], '%Y-%m-%d').date()
            if current_date > deadline_date and not job.get('is_expired', False):
                job['is_expired'] = True
                job['status'] = 'closed'
                updated = True
        except (ValueError, TypeError):
            continue
    
    if updated:
        Job.storage.write_all(jobs)

def rate_worker(worker_id, job_id):
    st.subheader("Rate Worker Performance")
    
    with st.form(key=f"rate_worker_{worker_id}_{job_id}"):
        rating = st.slider("Rating", 1, 5, 3)
        review = st.text_area("Review", help="Share your experience with this worker")
        submit = st.form_submit_button("Submit Rating")
        
        if submit:
            if not review:
                st.error("Please provide a review")
                return
                
            review_data = {
                "rating": rating,
                "review": review,
                "employer_id": st.session_state.user_id,
                "job_id": job_id,
                "date": str(datetime.now())
            }
            
            # Update worker's reviews in user storage
            users = user_storage.read_all()
            for i, user in enumerate(users):
                if user['id'] == worker_id:
                    if 'reviews' not in user:
                        user['reviews'] = []
                    user['reviews'].append(review_data)
                    # Calculate average rating
                    user['average_rating'] = sum(r['rating'] for r in user['reviews']) / len(user['reviews'])
                    users[i] = user
                    break
            
            user_storage.write_all(users)
            st.success("Rating submitted successfully!")
            st.rerun()

def rate_employer(employer_id, job_id):
    st.subheader("Rate Employer")
    
    with st.form(key=f"rate_employer_{employer_id}_{job_id}"):
        rating = st.slider("Rating", 1, 5, 3)
        review = st.text_area("Review", help="Share your experience with this employer")
        submit = st.form_submit_button("Submit Rating")
        
        if submit:
            if not review:
                st.error("Please provide a review")
                return
                
            review_data = {
                "rating": rating,
                "review": review,
                "worker_id": st.session_state.user_id,
                "job_id": job_id,
                "date": str(datetime.now())
            }
            
            # Update employer's reviews
            users = user_storage.read_all()
            for i, user in enumerate(users):
                if user['id'] == employer_id:
                    if 'reviews' not in user:
                        user['reviews'] = []
                    user['reviews'].append(review_data)
                    # Calculate average rating
                    user['average_rating'] = sum(r['rating'] for r in user['reviews']) / len(user['reviews'])
                    users[i] = user
                    break
            
            user_storage.write_all(users)
            st.success("Rating submitted successfully!")
            st.rerun()

def search_workers_page():
    st.title("Search Workers")
    
    # Search filters
    col1, col2 = st.columns(2)
    with col1:
        search_query = st.text_input("Search by name")
        location_filter = st.text_input("Location")
        min_rating = st.slider("Minimum Rating", 1, 5, 1)
    
    with col2:
        skill_filter = st.multiselect(
            "Skills",
            [
                "Electrician", "Plumber", "Carpenter", "Mason", "Painter",
                "HVAC Technician", "Welder", "Auto Mechanic", "Landscaper",
                "Roofer", "Construction Worker", "Tile Setter", "Drywall Installer"
            ]
        )
        min_experience = st.number_input("Minimum Years of Experience", min_value=0)
        max_hourly_rate = st.number_input("Maximum Hourly Rate ($)", min_value=0)
    
    # Get all workers
    users = user_storage.read_all()
    workers = [u for u in users if u.get('user_type') == 'worker']
    
    # Apply filters
    if search_query:
        workers = [w for w in workers if search_query.lower() in 
                  f"{w.get('first_name', '')} {w.get('last_name', '')}".lower()]
    if location_filter:
        workers = [w for w in workers if location_filter.lower() in w.get('location', '').lower()]
    if skill_filter:
        workers = [w for w in workers if any(skill in w.get('trade_skills', []) for skill in skill_filter)]
    if min_experience > 0:
        workers = [w for w in workers if w.get('experience', 0) >= min_experience]
    if max_hourly_rate > 0:
        workers = [w for w in workers if w.get('hourly_rate', 0) <= max_hourly_rate]
    workers = [w for w in workers if w.get('average_rating', 0) >= min_rating]
    
    # Display workers
    st.subheader(f"Found {len(workers)} Workers")
    for worker in workers:
        with st.expander(
            f"{worker.get('first_name', '')} {worker.get('last_name', '')} - "
            f"⭐ {worker.get('average_rating', 'No ratings yet')}"
        ):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.write(f"**Location:** {worker.get('location', 'Not specified')}")
                st.write(f"**Experience:** {worker.get('experience', 0)} years")
                st.write(f"**Hourly Rate:** ${worker.get('hourly_rate', 'Not specified')}")
                st.write("**Skills:**")
                for skill in worker.get('trade_skills', []):
                    st.write(f"- {skill}")
                
                # Show reviews
                if worker.get('reviews'):
                    st.write("**Recent Reviews:**")
                    for review in sorted(worker['reviews'], 
                                      key=lambda x: datetime.strptime(x['date'], '%Y-%m-%d %H:%M:%S.%f'),
                                      reverse=True)[:3]:
                        st.write(f"⭐ {review['rating']} - {review['review']}")
            
            with col2:
                if st.button("View Profile", key=f"view_{worker['id']}"):
                    # Implement view profile functionality
                    pass

def main():
    init_session_state()
    create_navbar()
    
    if st.session_state.page == 'home':
        home_page()
    elif st.session_state.page == 'settings' and st.session_state.logged_in:
        settings_page()
    elif st.session_state.page == 'register':
        register_page()
    elif st.session_state.page == 'login':
        login_page()
    elif st.session_state.page == 'profile' and st.session_state.logged_in:
        profile_page()
    elif st.session_state.page == 'create_job' and st.session_state.logged_in:
        create_job_page()
    elif st.session_state.page == 'jobs':
        search_jobs_page()
    elif st.session_state.page == 'workers' and st.session_state.logged_in:
        search_workers_page()
    elif st.session_state.page == 'applications' and st.session_state.logged_in:
        view_applications_page()

if __name__ == "__main__":
    main() 