"""
Phase 10: Database Models (SQLAlchemy ORM)
AI-Based Career Counseling and Recommendation System

Tables:
  1. Users
  2. StudentProfiles
  3. AcademicRecords
  4. StudentSkills
  5. StudentInterests
  6. Assessments
  7. CareerCategories
  8. Predictions
  9. PredictionExplanations
  10. CareerRoadmaps
  11. ChatSessions
  12. ChatMessages
"""

import datetime
from sqlalchemy import (
    Column, Integer, String, Float, Boolean, Text, DateTime, ForeignKey, JSON
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id            = Column(Integer, primary_key=True, index=True)
    user_id       = Column(String(64), unique=True, index=True, nullable=False)
    email         = Column(String(128), unique=True, index=True, nullable=False)
    password_hash = Column(String(256), nullable=False)
    full_name     = Column(String(128), nullable=False)
    university    = Column(String(128), nullable=True)
    academic_year = Column(Integer, nullable=True)
    created_at    = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    profile       = relationship("StudentProfile", back_populates="user", uselist=False)
    assessments   = relationship("Assessment", back_populates="user")
    predictions   = relationship("Prediction", back_populates="user")
    chat_sessions = relationship("ChatSession", back_populates="user")


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id                  = Column(Integer, primary_key=True, index=True)
    user_id             = Column(String(64), ForeignKey("users.user_id"), nullable=False, unique=True)
    hours_per_day       = Column(Float, nullable=False)
    logical_quotient    = Column(Integer, nullable=False)
    hackathons          = Column(Integer, default=0)
    coding_skills       = Column(Integer, nullable=False)
    public_speaking     = Column(Integer, nullable=False)
    can_work_long       = Column(Boolean, default=True)
    self_learning       = Column(Boolean, default=True)
    extra_courses       = Column(Boolean, default=False)
    certifications      = Column(String(128), nullable=True)
    workshops           = Column(String(128), nullable=True)
    reading_writing     = Column(String(32), default="medium")
    memory_capability   = Column(String(32), default="medium")
    interested_subjects = Column(String(128), nullable=True)
    job_or_studies      = Column(String(32), default="job")
    company_type        = Column(String(128), nullable=True)
    introvert           = Column(Boolean, default=False)
    management_technical= Column(String(32), default="Technical")
    current_education_stage = Column(String(32), default="bachelors")
    academic_stream     = Column(String(64), nullable=True)
    updated_at          = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    user                = relationship("User", back_populates="profile")
    academic_record     = relationship("AcademicRecord", back_populates="profile", uselist=False)
    skills              = relationship("StudentSkill", back_populates="profile")
    interests           = relationship("StudentInterest", back_populates="profile")


class AcademicRecord(Base):
    __tablename__ = "academic_records"

    id              = Column(Integer, primary_key=True, index=True)
    profile_id      = Column(Integer, ForeignKey("student_profiles.id"), nullable=False)
    os_pct          = Column(Float, nullable=False)
    algorithms_pct  = Column(Float, nullable=False)
    programming_pct = Column(Float, nullable=False)
    se_pct          = Column(Float, nullable=False)
    networks_pct    = Column(Float, nullable=False)
    electronics_pct = Column(Float, nullable=False)
    arch_pct        = Column(Float, nullable=False)
    math_pct        = Column(Float, nullable=False)
    comm_pct        = Column(Float, nullable=False)
    average_pct     = Column(Float, nullable=True)

    profile         = relationship("StudentProfile", back_populates="academic_record")


class StudentSkill(Base):
    __tablename__ = "student_skills"

    id         = Column(Integer, primary_key=True, index=True)
    profile_id = Column(Integer, ForeignKey("student_profiles.id"), nullable=False)
    skill_name = Column(String(64), nullable=False)
    proficiency= Column(String(32), default="Intermediate")

    profile    = relationship("StudentProfile", back_populates="skills")


class StudentInterest(Base):
    __tablename__ = "student_interests"

    id          = Column(Integer, primary_key=True, index=True)
    profile_id  = Column(Integer, ForeignKey("student_profiles.id"), nullable=False)
    domain_name = Column(String(64), nullable=False)

    profile     = relationship("StudentProfile", back_populates="interests")


class Assessment(Base):
    __tablename__ = "assessments"

    id         = Column(Integer, primary_key=True, index=True)
    user_id    = Column(String(64), ForeignKey("users.user_id"), nullable=False)
    education_stage = Column(String(32), default="bachelors")
    academic_stream = Column(String(64), nullable=True)
    raw_input  = Column(JSON, nullable=False)
    status     = Column(String(32), default="completed")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user       = relationship("User", back_populates="assessments")


class CareerCategory(Base):
    __tablename__ = "career_categories"

    id               = Column(Integer, primary_key=True, index=True)
    career_code      = Column(Integer, unique=True, index=True)
    career_name      = Column(String(128), unique=True, nullable=False)
    category_cluster = Column(String(64), nullable=True)
    description      = Column(Text, nullable=True)
    technical_skills = Column(JSON, nullable=True)
    soft_skills      = Column(JSON, nullable=True)

    roadmaps         = relationship("CareerRoadmap", back_populates="career")


class CareerRoadmap(Base):
    __tablename__ = "career_roadmaps"

    id           = Column(Integer, primary_key=True, index=True)
    career_id    = Column(Integer, ForeignKey("career_categories.id"), nullable=False)
    level        = Column(String(32), nullable=False) # beginner, intermediate, advanced
    milestones   = Column(JSON, nullable=False)
    projects     = Column(JSON, nullable=True)

    career       = relationship("CareerCategory", back_populates="roadmaps")


class Prediction(Base):
    __tablename__ = "predictions"

    id            = Column(Integer, primary_key=True, index=True)
    prediction_id = Column(String(64), unique=True, index=True, nullable=False)
    user_id       = Column(String(64), ForeignKey("users.user_id"), nullable=False)
    top_career    = Column(String(128), nullable=False)
    top_score     = Column(Float, nullable=False)
    top5_results  = Column(JSON, nullable=False)
    model_version = Column(String(32), default="ANN-v1.0")
    created_at    = Column(DateTime, default=datetime.datetime.utcnow)

    user          = relationship("User", back_populates="predictions")
    explanation   = relationship("PredictionExplanation", back_populates="prediction", uselist=False)


class PredictionExplanation(Base):
    __tablename__ = "prediction_explanations"

    id                  = Column(Integer, primary_key=True, index=True)
    prediction_id       = Column(String(64), ForeignKey("predictions.prediction_id"), nullable=False, unique=True)
    explanation_method  = Column(String(64), default="Permutation/SHAP")
    feature_attributions= Column(JSON, nullable=False)
    summary_text        = Column(Text, nullable=True)

    prediction          = relationship("Prediction", back_populates="explanation")


class ChatSession(Base):
    __tablename__ = "chat_sessions"

    id         = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(64), unique=True, index=True, nullable=False)
    user_id    = Column(String(64), ForeignKey("users.user_id"), nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user       = relationship("User", back_populates="chat_sessions")
    messages   = relationship("ChatMessage", back_populates="session")


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id           = Column(Integer, primary_key=True, index=True)
    session_id   = Column(String(64), ForeignKey("chat_sessions.session_id"), nullable=False)
    user_message = Column(Text, nullable=False)
    bot_response = Column(Text, nullable=False)
    intent       = Column(String(64), nullable=True)
    confidence   = Column(Float, nullable=True)
    timestamp    = Column(DateTime, default=datetime.datetime.utcnow)

    session      = relationship("ChatSession", back_populates="messages")

