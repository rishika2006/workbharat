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