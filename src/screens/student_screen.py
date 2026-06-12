import streamlit as st

from src.ui.base_layout import style_background_dashboard, style_base_layout

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from PIL import Image
import numpy as np
from src.pipeline.face_pipeline import predict_attendance, get_face_embeddings, train_classifier
from src.pipeline.voice_pipeline import get_voice_embedding
from src.database.db import get_all_students, create_student, get_student_subjects, get_student_attendance, unenroll_student_to_subject, update_student_voice
import time

from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card


def _get_valid_student_data():
    """Returns student_data dict if valid, else None"""
    data = st.session_state.get('student_data')
    if data is None:
        return None
    # agar list aa gayi to pehla element lo
    if isinstance(data, list):
        data = data[0] if data else None
        if data:
            st.session_state.student_data = data  # fix in place
    if not isinstance(data, dict):
        return None
    return data


def student_dashboard():
    student_data = _get_valid_student_data()

    if not student_data:
        st.warning("Session expired. Please log in again.")
        st.session_state['is_logged_in'] = False
        st.session_state.pop('student_data', None)
        st.rerun()
        return

    student_id = student_data.get('student_id')
    if not student_id:
        st.error("Student data is incomplete. Please log in again.")
        st.session_state['is_logged_in'] = False
        st.session_state.pop('student_data', None)
        st.rerun()
        return

    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        st.subheader(f"""Welcome, {student_data['name']} """)
        if st.button("Logout", type='secondary', key='logout_btn', shortcut="control+backspace"):
            st.session_state['is_logged_in'] = False
            st.session_state.pop('student_data', None)
            st.rerun()

    st.space()

    c1, c2 = st.columns(2)
    with c1:
        st.header('Your Enrolled Subjects')
    with c2:
        if st.button('Enroll in Subject', type='primary', width='stretch', key='enroll_subject_btn'):
            enroll_dialog()

    st.divider()

    with st.spinner('Loading your enrolled subjects..'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {}

    for log in logs:
        sid = log['subject_id']
        if sid not in stats_map:
            stats_map[sid] = {"total": 0, "attended": 0}
        stats_map[sid]['total'] += 1
        if log.get('is_present'):
            stats_map[sid]['attended'] += 1

    cols = st.columns(2)
    for i, sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']

        stats = stats_map.get(sid, {"total": 0, "attended": 0})

        def unenroll_button(current_sid=sid, current_sub=sub):
            if st.button("Unenroll from this course", type='tertiary', width='stretch', key=f'unenroll_{current_sid}'):
                unenroll_student_to_subject(student_id, current_sid)
                st.toast(f"Unenrolled from {current_sub['name']} successfully!")
                st.rerun()

        with cols[i % 2]:
            subject_card(
                name=sub['name'],
                code=sub['subject_code'],
                section=sub['section'],
                stats=[
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button
            )

    voice_enrollment_section(student_data)
    footer_dashboard()


def voice_enrollment_section(student_data):
    st.divider()
    st.header('Voice Enrollment')

    has_voice = bool(student_data.get('voice_embedding'))

    if has_voice:
        st.success("✅ Your voice is enrolled for voice-based attendance.")
        st.caption("You can re-record below to update your voice profile.")
    else:
        st.info("Enroll your voice to enable voice-based attendance.")

    audio_data = st.audio_input('Record a short phrase like: I am present, My name is Akash.')

    if audio_data and st.button('Save Voice Profile', type='primary', key='enroll_voice_btn'):
        with st.spinner('Processing your voice..'):
            voice_emb = get_voice_embedding(audio_data.read())

            if voice_emb:
                update_student_voice(student_data.get('student_id'), voice_emb)
                st.session_state.student_data['voice_embedding'] = voice_emb
                st.toast('Voice profile saved successfully!')
                time.sleep(1)
                st.rerun()
            else:
                st.error('Could not process your voice. Please try again.')


def student_screen():
    style_background_dashboard()
    style_base_layout()

    if "student_data" in st.session_state:
        student_dashboard()
        return

    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home", type='secondary', key='back_home_btn', shortcut="control+backspace"):
            st.session_state['login_type'] = None
            st.rerun()

    st.header('Login using FaceID', text_alignment='center')
    st.space()
    st.space()

    show_registration = False
    photo_source = st.camera_input("Position your face in the center")

    st.divider()
    with st.container(border=True):
        st.subheader('Optional : Voice Enrollment')
        st.info("Enroll your voice for voice only attendance")
        audio_data = st.audio_input('Record a short phrase like: I am present, My name is Akash.')
        if audio_data:
            st.session_state['pending_voice_audio'] = audio_data

    if photo_source:
        img = np.array(Image.open(photo_source))

        with st.spinner('AI is scanning..'):
            detected, all_ids, num_faces = predict_attendance(img)

            if num_faces == 0:
                st.warning('Face not found!')
            elif num_faces > 1:
                st.warning('Multiple faces found')
            else:
                if detected:
                    student_id = list(detected.keys())[0]
                    all_students = get_all_students()
                    student = next((s for s in all_students if s['student_id'] == student_id), None)

                    if student:
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.student_data = student  # already a dict
                        st.toast(f"Welcome Back {student['name']}")
                        time.sleep(1)
                        st.rerun()
                else:
                    st.info('Face not recognized! You might be a new student!')
                    show_registration = True

    if show_registration:
        with st.container(border=True):
            st.header('Register new Profile')
            new_name = st.text_input("Enter your name", placeholder='E.g. Hamza Rizvi')

            if st.button('Create Account', type='primary', key='create_account_btn'):
                if new_name:
                    with st.spinner('Creating profile..'):
                        img = np.array(Image.open(photo_source))
                        encodings = get_face_embeddings(img)
                        if encodings:
                            face_emb = encodings[0].tolist()

                            voice_emb = None
                            pending_audio = st.session_state.get('pending_voice_audio')
                            if pending_audio:
                                voice_emb = get_voice_embedding(pending_audio.read())

                            response_data = create_student(new_name, face_embedding=face_emb, voice_embedding=voice_emb)

                            if response_data:
                                train_classifier()
                                st.session_state.is_logged_in = True
                                st.session_state.user_role = 'student'
                                # response_data is a list, take first element
                                student_record = response_data[0] if isinstance(response_data, list) else response_data
                                st.session_state.student_data = student_record
                                st.session_state.pop('pending_voice_audio', None)
                                st.toast(f'Profile Created! Hi {new_name}!')
                                time.sleep(1)
                                st.rerun()
                        else:
                            st.error('Could not capture your facial features for registration')
                else:
                    st.warning('Please enter your name!')

    footer_dashboard()