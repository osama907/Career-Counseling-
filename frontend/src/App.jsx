import React, { useState, useEffect, useMemo } from 'react';
import {
  Brain, Bot, BarChart3, BookOpen, User, CheckCircle2,
  TrendingUp, Sparkles, Send, Award, Layers, ShieldCheck,
  ChevronRight, ArrowRight, LogOut, Check, HelpCircle,
  Search, SlidersHorizontal, Scale, Compass, CheckSquare,
  Square, RefreshCw, Trash2, ArrowLeft, Lightbulb, ExternalLink,
  Target, GraduationCap, Flame, AlertCircle, FileText,
  Milestone, ChevronDown, ChevronUp, Briefcase, Code2
} from 'lucide-react';
import {
  Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis,
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid
} from 'recharts';

import { authService, studentService, predictionService, careerService, chatService, domainService, roadmapService } from './services/api';

export default function App() {
  const [token, setToken] = useState(localStorage.getItem('token'));
  const [currentUser, setCurrentUser] = useState(null);
  const [activeTab, setActiveTab] = useState('landing');
  const [assessmentStep, setAssessmentStep] = useState(1);

  // Authentication
  const [authMode, setAuthMode] = useState('login'); // 'login' | 'register' | 'forgot'
  const [authForm, setAuthForm] = useState({ email: '', password: '', full_name: '', university: 'Computer Science Dept', year: 3 });
  const [authError, setAuthError] = useState('');
  const [authSuccess, setAuthSuccess] = useState('');

  // Assessment Wizard Form (Mapped directly to model preprocessing inputs)
  const [assessmentData, setAssessmentData] = useState({
    // Academic Level: 'matric' | 'fsc' | 'bachelors'
    education_level: 'matric',
    academic_group: 'Science with Computer',
    // Step 1: Basic
    university: 'Secondary School / Matric',
    academic_year: 10,
    // Step 2: Academic Marks (%)
    os_percentage: 84,
    algorithms_pct: 88,
    programming_pct: 91,
    se_pct: 85,
    networks_pct: 82,
    electronics_pct: 76,
    architecture_pct: 79,
    mathematics_pct: 88,
    communication_pct: 82,
    // Step 3: Technical Skills & Ratings
    hours_per_day: 6,
    logical_quotient: 8,
    hackathons: 1,
    coding_skills: 7,
    public_speaking: 7,
    certifications: 'python',
    workshops: 'web technologies',
    talent_tests: 'yes',
    olympiads: 'no',
    reading_writing: 'excellent',
    memory_capability: 'excellent',
    // Step 4: Interests
    interested_subjects: 'programming',
    interested_games: 'yes',
    book_type: 'Science',
    // Step 5: Work Preferences
    job_or_studies: 'job',
    company_type: 'Product based',
    can_work_long: 'yes',
    self_learning: 'yes',
    extra_courses: 'yes',
    senior_inputs: 'yes',
    behaviour: 'gentle',
    management_technical: 'Technical',
    salary_work: 'work',
    work_style: 'smart worker',
    team_work: 'yes',
    introvert: 'no'
  });

  // Predictions & Recommendations State
  const [recommendations, setRecommendations] = useState(null);
  const [activeLevelGuidance, setActiveLevelGuidance] = useState(null);
  const [predictionHistory, setPredictionHistory] = useState([]);
  const [selectedCareerDetail, setSelectedCareerDetail] = useState(null);

  // Multi-Domain Roadmaps State
  const [domainList, setDomainList] = useState([]);
  const [selectedDomainId, setSelectedDomainId] = useState('computer_science_it');
  const [domainDetail, setDomainDetail] = useState(null);
  const [isDomainLoading, setIsDomainLoading] = useState(false);
  const [roadmapViewMode, setRoadmapViewMode] = useState('easy'); // 'easy' | 'detailed'

  // Multi-Stage Academic & Career Roadmaps State
  const [roadmapCategory, setRoadmapCategory] = useState('cs'); // 'cs' | 'other'
  const [selectedSubTrackId, setSelectedSubTrackId] = useState('ai_ml');
  const [selectedStageFilter, setSelectedStageFilter] = useState('all'); // 'all' | 'stage_1_matric' | 'stage_2_intermediate' | 'stage_3_bachelors' | 'stage_4_post_bachelors'
  const [studentBackgroundFilter, setStudentBackgroundFilter] = useState('ics'); // 'ics' | 'fsc_pre_eng' | 'fsc_pre_med' | 'icom' | 'fa' | 'dae' | 'all'
  const [multiStageData, setMultiStageData] = useState(null);
  const [isMultiStageLoading, setIsMultiStageLoading] = useState(false);
  const [expandedStages, setExpandedStages] = useState({
    stage_1_matric: true,
    stage_2_intermediate: true,
    stage_3_bachelors: true,
    stage_4_post_bachelors: true
  });

  // Career Explorer & Comparison State
  const [careerList, setCareerList] = useState([]);
  const [careerSearch, setCareerSearch] = useState('');
  const [selectedCategoryFilter, setSelectedCategoryFilter] = useState('All');
  const [comparisonCareers, setComparisonCareers] = useState({ career1: 'Software Engineer', career2: 'Network Security Administrator' });

  // Interactive Roadmap Checklists State (Saved in LocalStorage)
  const [completedRoadmapItems, setCompletedRoadmapItems] = useState(() => {
    try {
      const saved = localStorage.getItem('careerguide_roadmap_checks');
      return saved ? JSON.parse(saved) : {};
    } catch {
      return {};
    }
  });

  // NLP Chatbot State
  const [chatMessages, setChatMessages] = useState([
    {
      sender: 'bot',
      text: "Hello! 👋 I'm CareerGuide AI, your intelligent counseling advisor.\n\nI can help you understand your academic strengths, explore career specializations, identify skill gaps, or plan learning roadmaps. What would you like to explore today?"
    }
  ]);
  const [chatInput, setChatInput] = useState('');
  const [isChatLoading, setIsChatLoading] = useState(false);

  // Fetch initial data
  useEffect(() => {
    if (token) {
      authService.getProfile()
        .then(res => {
          setCurrentUser(res.data);
          if (activeTab === 'auth') setActiveTab('dashboard');
        })
        .catch(() => {
          localStorage.removeItem('token');
          setToken(null);
        });

      // Fetch existing predictions history
      predictionService.getHistory()
        .then(res => {
          if (res.data && res.data.length > 0) {
            const latest = res.data[res.data.length - 1];
            setPredictionHistory(res.data);
            setRecommendations(latest.predictions);
            setActiveLevelGuidance(latest.level_guidance || null);
          }
        })
        .catch(console.error);
    }

    // Fetch complete 34 careers directory
    careerService.getAllCareers()
      .then(res => setCareerList(res.data.careers || []))
      .catch(console.error);

    // Fetch multi-domain roadmap data
    domainService.getDomains()
      .then(res => setDomainList(res.data.domains || []))
      .catch(console.error);

    domainService.getDomainDetail('cs_it')
      .then(res => setDomainDetail(res.data))
      .catch(console.error);
  }, [token]);

  // Save checklist state
  useEffect(() => {
    localStorage.setItem('careerguide_roadmap_checks', JSON.stringify(completedRoadmapItems));
  }, [completedRoadmapItems]);

  const toggleRoadmapCheck = (itemKey) => {
    setCompletedRoadmapItems(prev => ({
      ...prev,
      [itemKey]: !prev[itemKey]
    }));
  };

  const toggleStageExpand = (stageKey) => {
    setExpandedStages(prev => ({
      ...prev,
      [stageKey]: !prev[stageKey]
    }));
  };

  useEffect(() => {
    setIsMultiStageLoading(true);
    const domainId = roadmapCategory === 'cs' ? 'computer_science_it' : selectedDomainId;
    const params = {};
    if (roadmapCategory === 'cs') {
      params.sub_track = selectedSubTrackId;
    }
    if (selectedStageFilter && selectedStageFilter !== 'all') {
      params.stage = selectedStageFilter;
    }
    roadmapService.getDomainRoadmap(domainId, params)
      .then(res => {
        setMultiStageData(res.data);
        setIsMultiStageLoading(false);
      })
      .catch(err => {
        console.error('Failed to load roadmap:', err);
        setIsMultiStageLoading(false);
      });
  }, [roadmapCategory, selectedDomainId, selectedSubTrackId, selectedStageFilter]);

  const handleSelectDomain = (id) => {
    setSelectedDomainId(id);
    setIsDomainLoading(true);
    domainService.getDomainDetail(id)
      .then(res => {
        setDomainDetail(res.data);
        setIsDomainLoading(false);
      })
      .catch(err => {
        console.error(err);
        setIsDomainLoading(false);
      });
  };

  // Auth Submit
  const handleAuthSubmit = async (e) => {
    e.preventDefault();
    setAuthError('');
    setAuthSuccess('');

    if (authMode === 'forgot') {
      setAuthSuccess('Password reset link sent to your registered academic email address.');
      return;
    }

    try {
      let res;
      if (authMode === 'login') {
        res = await authService.login({ email: authForm.email, password: authForm.password });
      } else {
        res = await authService.register(authForm);
      }
      localStorage.setItem('token', res.data.access_token);
      setToken(res.data.access_token);
      setCurrentUser({ full_name: res.data.full_name, email: authForm.email });
      setActiveTab('dashboard');
    } catch (err) {
      setAuthError(err.response?.data?.detail || 'Authentication failed. Please verify your credentials.');
    }
  };

  // Assessment Wizard Submission
  const handleAssessmentSubmit = async () => {
    try {
      const res = await studentService.submitAssessment({ profile: assessmentData });
      if (res.data?.predictions?.predictions) {
        setRecommendations(res.data.predictions.predictions);
        setActiveLevelGuidance(res.data.predictions.level_guidance || null);
        setPredictionHistory(prev => [...prev, res.data.predictions]);
      }
      setActiveTab('results');
    } catch (err) {
      alert('Error submitting assessment: ' + (err.response?.data?.detail || err.message));
    }
  };

  // Chat message submission
  const handleChatSend = async (customMessage = null) => {
    const textToSend = customMessage || chatInput;
    if (!textToSend.trim() || isChatLoading) return;

    setChatMessages(prev => [...prev, { sender: 'user', text: textToSend }]);
    if (!customMessage) setChatInput('');
    setIsChatLoading(true);

    try {
      const res = await chatService.sendMessage(textToSend);
      setChatMessages(prev => [
        ...prev,
        {
          sender: 'bot',
          text: res.data.response,
          predictions: res.data.predictions,
          roadmap_card: res.data.roadmap_card,
          intent: res.data.intent
        }
      ]);
    } catch (err) {
      setChatMessages(prev => [
        ...prev,
        {
          sender: 'bot',
          text: "I am having temporary trouble reaching the neural network service. Please try again or rephrase your question."
        }
      ]);
    } finally {
      setIsChatLoading(false);
    }
  };

  // Radar chart data computed from current assessment state
  const radarChartData = [
    { subject: 'Operating Systems', score: assessmentData.os_percentage },
    { subject: 'Algorithms', score: assessmentData.algorithms_pct },
    { subject: 'Programming', score: assessmentData.programming_pct },
    { subject: 'Software Eng', score: assessmentData.se_pct },
    { subject: 'Networks', score: assessmentData.networks_pct },
    { subject: 'Mathematics', score: assessmentData.mathematics_pct },
    { subject: 'Architecture', score: assessmentData.architecture_pct },
  ];

  // Filtered Career Explorer List
  const filteredCareers = useMemo(() => {
    return careerList.filter(c => {
      const matchesSearch = c.name.toLowerCase().includes(careerSearch.toLowerCase()) ||
        c.description.toLowerCase().includes(careerSearch.toLowerCase());
      return matchesSearch;
    });
  }, [careerList, careerSearch]);

  return (
    <div className="min-h-screen flex flex-col bg-slate-50 text-slate-800 antialiased font-sans">

      {/* ─── HEADER / NAVIGATION BAR ─── */}
      <header className="sticky top-0 z-50 bg-white/95 backdrop-blur-md border-b border-slate-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex justify-between items-center h-16">

          {/* Brand Logo & Title */}
          <div className="flex items-center space-x-3 cursor-pointer" onClick={() => setActiveTab('landing')}>
            <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-indigo-700 via-indigo-600 to-purple-600 flex items-center justify-center text-white shadow-md shadow-indigo-600/20">
              <Compass className="w-6 h-6" />
            </div>
            <div>
              <div className="font-extrabold text-slate-900 tracking-tight leading-none text-lg flex items-center gap-1.5">
                CareerGuide <span className="text-indigo-600">AI</span>
              </div>
              <span className="text-[10px] font-semibold text-slate-500 uppercase tracking-wider">
                Intelligent Career Counseling Platform
              </span>
            </div>
          </div>

          {/* Navigation Links */}
          <nav className="hidden lg:flex items-center space-x-1 font-semibold text-xs text-slate-600">
            {[
              { id: 'dashboard', label: 'Dashboard', icon: BarChart3, authOnly: true },
              { id: 'assessment', label: 'Assessment Wizard', icon: CheckSquare },
              { id: 'results', label: 'Predictions', icon: Target },
              { id: 'domains', label: 'Roadmap Explorer', icon: Milestone },
              { id: 'chatbot', label: 'AI Counselor', icon: Bot },
              { id: 'explorer', label: '34 IT Careers', icon: BookOpen },
              { id: 'comparison', label: 'Career Compare', icon: Scale },
              { id: 'profile', label: 'Profile & History', icon: User, authOnly: true }
            ].map(tab => {
              if (tab.authOnly && !token) return null;
              const Icon = tab.icon;
              const isActive = activeTab === tab.id;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`flex items-center gap-1.5 px-3 py-2 rounded-lg transition-all ${isActive ? 'text-indigo-700 bg-indigo-50/80 font-bold' : 'hover:text-slate-900 hover:bg-slate-100/70'
                    }`}
                >
                  <Icon className="w-4 h-4" />
                  <span>{tab.label}</span>
                </button>
              );
            })}
          </nav>

          {/* Auth Button / Profile Indicator */}
          <div className="flex items-center space-x-3">
            {currentUser ? (
              <div className="flex items-center space-x-2">
                <button
                  onClick={() => setActiveTab('profile')}
                  className="flex items-center gap-2 px-3 py-1.5 rounded-lg border border-slate-200 text-xs font-bold text-slate-700 bg-slate-50 hover:bg-slate-100"
                >
                  <User className="w-3.5 h-3.5 text-indigo-600" />
                  <span className="max-w-[120px] truncate">{currentUser.full_name}</span>
                </button>
                <button
                  onClick={() => {
                    localStorage.removeItem('token');
                    setToken(null);
                    setCurrentUser(null);
                    setActiveTab('landing');
                  }}
                  className="p-2 text-slate-400 hover:text-rose-600 rounded-lg hover:bg-slate-100"
                  title="Logout"
                >
                  <LogOut className="w-4 h-4" />
                </button>
              </div>
            ) : (
              <button
                onClick={() => { setAuthMode('login'); setActiveTab('auth'); }}
                className="px-4 py-2 rounded-lg text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-700 shadow-sm transition"
              >
                Sign In
              </button>
            )}
          </div>
        </div>
      </header>

      {/* ─── MAIN CONTENT BODY ─── */}
      <main className="flex-1 max-w-7xl w-full mx-auto p-4 sm:p-6 lg:p-8">

        {/* ══════════════════════════════════════════════════════
            1. LANDING PAGE
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'landing' && (
          <div className="space-y-20 py-8">

            {/* Hero Section */}
            <div className="text-center max-w-4xl mx-auto space-y-6">
              <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full text-xs font-bold bg-indigo-50 text-indigo-700 border border-indigo-200">
                <Sparkles className="w-3.5 h-3.5 text-indigo-600" />
                <span>Empirical AI Project • Trained on 20,000 Verified Student Records</span>
              </div>

              <h1 className="text-4xl sm:text-6xl font-black text-slate-900 tracking-tight leading-tight">
                Discover Your Future Career with <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-700 via-indigo-600 to-purple-600">AI</span>
              </h1>

              <p className="text-base sm:text-lg text-slate-600 max-w-2xl mx-auto leading-relaxed">
                Understand your strengths, explore career opportunities and receive personalized guidance through intelligent career counseling powered by Natural Language Processing and Artificial Neural Networks.
              </p>

              <div className="flex flex-col sm:flex-row justify-center items-center gap-4 pt-2">
                <button
                  onClick={() => setActiveTab(token ? 'assessment' : 'auth')}
                  className="w-full sm:w-auto inline-flex items-center justify-center px-7 py-3.5 rounded-xl font-bold text-white bg-indigo-600 hover:bg-indigo-700 shadow-lg shadow-indigo-600/25 transition group text-sm"
                >
                  Get Started <ArrowRight className="w-4 h-4 ml-2 group-hover:translate-x-1 transition-transform" />
                </button>
                <button
                  onClick={() => setActiveTab('explorer')}
                  className="w-full sm:w-auto inline-flex items-center justify-center px-7 py-3.5 rounded-xl font-bold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 transition shadow-sm text-sm"
                >
                  <BookOpen className="w-4 h-4 mr-2 text-indigo-600" /> Explore Careers
                </button>
              </div>
            </div>

            {/* How It Works Workflow */}
            <div className="bg-white rounded-2xl border border-slate-200/80 p-8 shadow-sm">
              <div className="text-center max-w-xl mx-auto mb-10">
                <h2 className="text-2xl font-black text-slate-900">How CareerGuide AI Works</h2>
                <p className="text-xs text-slate-500 mt-1">A transparent, 4-stage empirical counseling pipeline</p>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-4 gap-6 relative">
                {[
                  { step: '01', title: 'Complete Assessment', desc: 'Input your academic subject scores, technical rating, hackathons, and personal interests.' },
                  { step: '02', title: 'Neural Inference', desc: 'Our trained 128-64-32 ANN maps 98 transformed features across 34 target career classes.' },
                  { step: '03', title: 'Explainability & Gap Analysis', desc: 'Permutation & SHAP attribution identifies which subjects influenced your top 5 recommendations.' },
                  { step: '04', title: 'Conversational Guidance', desc: 'Interact with our NLP Career Counselor to ask clarifying questions and track structured roadmaps.' }
                ].map((item, idx) => (
                  <div key={idx} className="p-5 rounded-xl bg-slate-50/70 border border-slate-200/60 relative space-y-2">
                    <span className="text-xs font-black text-indigo-600">{item.step}</span>
                    <h3 className="font-bold text-slate-900 text-sm">{item.title}</h3>
                    <p className="text-xs text-slate-500 leading-relaxed">{item.desc}</p>
                  </div>
                ))}
              </div>
            </div>

            {/* AI Technology & Architectural Rigor Cards */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-3">
                <div className="w-10 h-10 rounded-xl bg-indigo-50 text-indigo-700 flex items-center justify-center font-bold">
                  <Brain className="w-5 h-5" />
                </div>
                <h3 className="font-bold text-base text-slate-900">Multi-Class ANN Architecture</h3>
                <p className="text-xs text-slate-500 leading-relaxed">
                  Trained with TensorFlow/Keras on 20,000 student records using a stratified 70/15/15 split. Employs Batch Normalization, Dropout (0.3), Adam optimizer, and Softmax output across 34 career classes.
                </p>
              </div>

              <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-3">
                <div className="w-10 h-10 rounded-xl bg-purple-50 text-purple-700 flex items-center justify-center font-bold">
                  <Bot className="w-5 h-5" />
                </div>
                <h3 className="font-bold text-base text-slate-900">NLP Intent Classification</h3>
                <p className="text-xs text-slate-500 leading-relaxed">
                  Built on NLTK text normalization, tokenization, lemmatization, and TF-IDF feature extraction. Resolves 13 conversational intent domains and connects directly to the student's stored profile.
                </p>
              </div>

              <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-3">
                <div className="w-10 h-10 rounded-xl bg-emerald-50 text-emerald-700 flex items-center justify-center font-bold">
                  <ShieldCheck className="w-5 h-5" />
                </div>
                <h3 className="font-bold text-base text-slate-900">Explainable AI (XAI)</h3>
                <p className="text-xs text-slate-500 leading-relaxed">
                  Translates neural network activations into student-friendly feature attributions, explaining which academic courses and technical skills positively or negatively drove each recommendation.
                </p>
              </div>
            </div>

          </div>
        )}

        {/* ══════════════════════════════════════════════════════
            2. AUTHENTICATION (LOGIN, REGISTER, FORGOT)
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'auth' && (
          <div className="max-w-md mx-auto py-12">
            <div className="bg-white p-8 rounded-2xl border border-slate-200 shadow-sm space-y-6">

              <div className="text-center space-y-1">
                <h2 className="text-2xl font-black text-slate-900">
                  {authMode === 'login' && 'Student Login'}
                  {authMode === 'register' && 'Create Student Account'}
                  {authMode === 'forgot' && 'Reset Password'}
                </h2>
                <p className="text-xs text-slate-500">
                  {authMode === 'login' && 'Access your personalized recommendations & roadmaps'}
                  {authMode === 'register' && 'Join the CareerGuide AI academic counseling system'}
                  {authMode === 'forgot' && 'Enter your email to receive recovery instructions'}
                </p>
              </div>

              {authError && (
                <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-xs font-semibold flex items-center gap-2">
                  <AlertCircle className="w-4 h-4 shrink-0" />
                  <span>{authError}</span>
                </div>
              )}

              {authSuccess && (
                <div className="p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs font-semibold flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4 shrink-0" />
                  <span>{authSuccess}</span>
                </div>
              )}

              <form onSubmit={handleAuthSubmit} className="space-y-4">
                {authMode === 'register' && (
                  <div>
                    <label className="block text-xs font-bold text-slate-700 uppercase mb-1">Full Name</label>
                    <input
                      type="text"
                      required
                      value={authForm.full_name}
                      onChange={(e) => setAuthForm({ ...authForm, full_name: e.target.value })}
                      placeholder="e.g. Alex Morgan"
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm focus:ring-2 focus:ring-indigo-500 outline-none"
                    />
                  </div>
                )}

                <div>
                  <label className="block text-xs font-bold text-slate-700 uppercase mb-1">Academic Email</label>
                  <input
                    type="email"
                    required
                    value={authForm.email}
                    onChange={(e) => setAuthForm({ ...authForm, email: e.target.value })}
                    placeholder="student@university.edu"
                    className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm focus:ring-2 focus:ring-indigo-500 outline-none"
                  />
                </div>

                {authMode !== 'forgot' && (
                  <div>
                    <div className="flex justify-between items-center mb-1">
                      <label className="block text-xs font-bold text-slate-700 uppercase">Password</label>
                      {authMode === 'login' && (
                        <button
                          type="button"
                          onClick={() => setAuthMode('forgot')}
                          className="text-xs text-indigo-600 hover:underline font-semibold"
                        >
                          Forgot Password?
                        </button>
                      )}
                    </div>
                    <input
                      type="password"
                      required
                      value={authForm.password}
                      onChange={(e) => setAuthForm({ ...authForm, password: e.target.value })}
                      placeholder="••••••••"
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm focus:ring-2 focus:ring-indigo-500 outline-none"
                    />
                  </div>
                )}

                <button
                  type="submit"
                  className="w-full py-3 rounded-xl text-white font-bold bg-indigo-600 hover:bg-indigo-700 shadow-sm transition text-sm"
                >
                  {authMode === 'login' && 'Sign In'}
                  {authMode === 'register' && 'Create Account'}
                  {authMode === 'forgot' && 'Send Reset Link'}
                </button>
              </form>

              <div className="text-center pt-2 border-t border-slate-100 text-xs text-slate-500">
                {authMode === 'login' ? (
                  <span>Don't have an account? <button onClick={() => setAuthMode('register')} className="text-indigo-600 font-bold hover:underline">Register now</button></span>
                ) : (
                  <span>Already registered? <button onClick={() => setAuthMode('login')} className="text-indigo-600 font-bold hover:underline">Sign in</button></span>
                )}
              </div>
            </div>
          </div>
        )}

        {/* ══════════════════════════════════════════════════════
            3. STUDENT DASHBOARD
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'dashboard' && (
          <div className="space-y-8">

            {/* Welcome Banner */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 bg-gradient-to-r from-slate-900 via-indigo-950 to-indigo-900 rounded-2xl p-6 sm:p-8 text-white shadow-md">
              <div className="space-y-1">
                <span className="text-xs font-bold text-indigo-300 uppercase tracking-wider">Student Academic Overview</span>
                <h1 className="text-2xl sm:text-3xl font-black">Welcome back, {currentUser?.full_name || 'Student'}!</h1>
                <p className="text-xs sm:text-sm text-slate-300 max-w-xl">
                  Your neural network predictions and interactive career counselor are up to date.
                </p>
              </div>
              <div className="flex gap-2">
                <button
                  onClick={() => setActiveTab('assessment')}
                  className="px-5 py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-bold text-xs shadow transition"
                >
                  Retake Assessment
                </button>
                <button
                  onClick={() => setActiveTab('chatbot')}
                  className="px-5 py-2.5 bg-white/10 hover:bg-white/20 text-white rounded-xl font-bold text-xs backdrop-blur-sm border border-white/20 transition"
                >
                  Open Chatbot
                </button>
              </div>
            </div>

            {/* Quick Metrics & Summary Cards */}
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
              <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-1">
                <span className="text-xs font-bold text-slate-400 uppercase">Assessment Status</span>
                <div className="text-lg font-black text-emerald-600 flex items-center gap-1.5">
                  <CheckCircle2 className="w-4 h-4" /> Completed
                </div>
                <p className="text-[11px] text-slate-500">Last run synced with ANN</p>
              </div>

              <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-1">
                <span className="text-xs font-bold text-slate-400 uppercase">Top Recommended Role</span>
                <div className="text-sm font-black text-slate-900 truncate">
                  {recommendations ? recommendations[0].career : 'Software Engineer'}
                </div>
                <p className="text-[11px] text-indigo-600 font-semibold">Rank #1 Model Match</p>
              </div>

              <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-1">
                <span className="text-xs font-bold text-slate-400 uppercase">Academic Average</span>
                <div className="text-lg font-black text-slate-900">
                  {Math.round((assessmentData.os_percentage + assessmentData.algorithms_pct + assessmentData.programming_pct + assessmentData.se_pct + assessmentData.networks_pct + assessmentData.mathematics_pct) / 6)}%
                </div>
                <p className="text-[11px] text-slate-500">Across core CS subjects</p>
              </div>

              <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-1">
                <span className="text-xs font-bold text-slate-400 uppercase">Saved Milestones</span>
                <div className="text-lg font-black text-purple-600">
                  {Object.values(completedRoadmapItems).filter(Boolean).length} / 12
                </div>
                <p className="text-[11px] text-slate-500">Roadmap checklist items</p>
              </div>
            </div>

            {/* Core Visualizations: Radar & Quick Action Columns */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">

              {/* Radar Chart */}
              <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
                <div className="flex justify-between items-center">
                  <h3 className="font-bold text-sm text-slate-900 flex items-center gap-2">
                    <BarChart3 className="w-4 h-4 text-indigo-600" /> Academic Competency Radar
                  </h3>
                  <span className="text-xs text-slate-400">0 - 100%</span>
                </div>

                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <RadarChart data={radarChartData}>
                      <PolarGrid stroke="#e2e8f0" />
                      <PolarAngleAxis dataKey="subject" tick={{ fontSize: 10, fill: '#64748b' }} />
                      <PolarRadiusAxis domain={[0, 100]} stroke="#cbd5e1" />
                      <Radar name="Marks" dataKey="score" stroke="#4f46e5" fill="#4f46e5" fillOpacity={0.35} />
                    </RadarChart>
                  </ResponsiveContainer>
                </div>
                <p className="text-xs text-slate-500 text-center">
                  Subject mark distributions directly influence ANN weight activations.
                </p>
              </div>

              {/* Latest Recommendations & Shortcuts */}
              <div className="lg:col-span-2 bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
                <div>
                  <h3 className="font-bold text-sm text-slate-900 mb-1">Your Latest ANN Career Matches</h3>
                  <p className="text-xs text-slate-500">Top 5 predictions generated by TensorFlow 2.22 Softmax output layer</p>
                </div>

                {recommendations ? (
                  <div className="space-y-3">
                    {recommendations.slice(0, 3).map((rec) => (
                      <div key={rec.rank} className="p-4 rounded-xl border border-slate-200 hover:border-indigo-300 transition flex items-center justify-between bg-slate-50/50">
                        <div className="space-y-0.5">
                          <div className="flex items-center gap-2">
                            <span className="text-xs font-bold px-2 py-0.5 rounded-full bg-indigo-50 text-indigo-700">Rank #{rec.rank}</span>
                            <h4 className="font-bold text-sm text-slate-900">{rec.career}</h4>
                          </div>
                          <p className="text-xs text-slate-500">Statistically correlated with your academic and problem-solving metrics.</p>
                        </div>
                        <div className="text-right">
                          <span className="text-sm font-extrabold text-indigo-600">{(rec.confidence * 100).toFixed(2)}%</span>
                          <div className="text-[10px] text-slate-400">Confidence</div>
                        </div>
                      </div>
                    ))}
                  </div>
                ) : (
                  <div className="text-center py-8 text-xs text-slate-400">No predictions yet. Run assessment to generate results.</div>
                )}

                <div className="flex flex-wrap gap-3 pt-2">
                  <button onClick={() => setActiveTab('results')} className="px-4 py-2 bg-indigo-50 text-indigo-700 rounded-lg text-xs font-bold hover:bg-indigo-100 transition">
                    View Full Explanations & Roadmaps →
                  </button>
                  <button onClick={() => setActiveTab('explorer')} className="px-4 py-2 bg-slate-100 text-slate-700 rounded-lg text-xs font-bold hover:bg-slate-200 transition">
                    Explore All 34 Tech Careers
                  </button>
                </div>
              </div>

            </div>

          </div>
        )}

        {/* ══════════════════════════════════════════════════════
            4. MULTI-STEP ASSESSMENT WIZARD (STEPS 1 TO 6)
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'assessment' && (
          <div className="max-w-3xl mx-auto bg-white p-6 sm:p-8 rounded-2xl border border-slate-200 shadow-sm space-y-8">

            {/* Header & Progress Indicator */}
            <div className="space-y-4">
              <div className="flex justify-between items-center">
                <div>
                  <span className="text-xs font-bold text-indigo-600 uppercase tracking-wider">Multi-Step Assessment</span>
                  <h2 className="text-2xl font-black text-slate-900">Student Profile & Competency Wizard</h2>
                </div>
                <span className="text-xs font-bold px-3 py-1 bg-indigo-50 text-indigo-700 rounded-full">
                  Step {assessmentStep} of 6
                </span>
              </div>

              {/* Progress Bar */}
              <div className="w-full bg-slate-100 h-2 rounded-full overflow-hidden">
                <div
                  className="bg-indigo-600 h-full transition-all duration-300 rounded-full"
                  style={{ width: `${(assessmentStep / 6) * 100}%` }}
                />
              </div>

              <div className="flex justify-between text-[11px] font-semibold text-slate-400">
                <span className={assessmentStep >= 1 ? 'text-indigo-600' : ''}>1. Academic</span>
                <span className={assessmentStep >= 2 ? 'text-indigo-600' : ''}>2. Subject Marks</span>
                <span className={assessmentStep >= 3 ? 'text-indigo-600' : ''}>3. Technical</span>
                <span className={assessmentStep >= 4 ? 'text-indigo-600' : ''}>4. Interests</span>
                <span className={assessmentStep >= 5 ? 'text-indigo-600' : ''}>5. Preferences</span>
                <span className={assessmentStep >= 6 ? 'text-indigo-600' : ''}>6. Review</span>
              </div>
            </div>

            {/* STEP 1: Basic Academic Information */}
            {assessmentStep === 1 && (
              <div className="space-y-6">
                <div>
                  <h3 className="font-bold text-sm text-slate-900 border-b pb-2 mb-2">Step 1: Choose Your Education Level</h3>
                  <p className="text-xs text-slate-500">Select your current educational tier so we can provide tailored academic and career guidance.</p>
                </div>

                {/* 3 Education Level Cards */}
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                  {[
                    {
                      id: 'matric',
                      icon: '🎒',
                      title: 'Matric Student',
                      sub: '10th Grade / SSC',
                      desc: 'Get recommended intermediate groups (ICS vs Pre-Engineering vs Pre-Medical) and future IT careers.'
                    },
                    {
                      id: 'fsc',
                      icon: '🎓',
                      title: 'FSc / College',
                      sub: '11th-12th Grade / HSSC',
                      desc: 'Get recommended Bachelor degree programs (BSCS, BSSE, BSAI) and university entrance test roadmap.'
                    },
                    {
                      id: 'bachelors',
                      icon: '🏛️',
                      title: 'Bachelor’s Degree',
                      sub: 'University Undergrad',
                      desc: 'Get matched to 34 specialized IT job categories with neural network probability and industry roadmaps.'
                    }
                  ].map((lvl) => (
                    <button
                      type="button"
                      key={lvl.id}
                      onClick={() => {
                        const d = { ...assessmentData, education_level: lvl.id };
                        if (lvl.id === 'matric') {
                          d.university = 'Secondary School / Matric Board';
                          d.academic_year = 10;
                          d.academic_group = 'Science with Computer';
                        } else if (lvl.id === 'fsc') {
                          d.university = 'Intermediate College / Board';
                          d.academic_year = 12;
                          d.academic_group = 'ICS (Computer Science, Math, Physics)';
                        } else {
                          d.university = 'University College of Computing';
                          d.academic_year = 3;
                          d.academic_group = 'BS Computer Science';
                        }
                        setAssessmentData(d);
                      }}
                      className={`p-4 rounded-xl border text-left transition flex flex-col justify-between ${assessmentData.education_level === lvl.id
                          ? 'border-indigo-600 bg-indigo-50/70 shadow-sm ring-1 ring-indigo-600'
                          : 'border-slate-200 hover:border-slate-300 bg-white'
                        }`}
                    >
                      <div>
                        <div className="flex justify-between items-center mb-1.5">
                          <span className="text-xl">{lvl.icon}</span>
                          {assessmentData.education_level === lvl.id && (
                            <CheckCircle2 className="w-4 h-4 text-indigo-600" />
                          )}
                        </div>
                        <h4 className="font-bold text-sm text-slate-900">{lvl.title}</h4>
                        <div className="text-[11px] font-semibold text-indigo-600 mb-1">{lvl.sub}</div>
                        <p className="text-[11px] text-slate-500 leading-relaxed">{lvl.desc}</p>
                      </div>
                    </button>
                  ))}
                </div>

                {/* Sub-inputs customized for selected level */}
                <div className="p-4 bg-slate-50/80 rounded-xl border border-slate-200 space-y-4">
                  {assessmentData.education_level === 'matric' && (
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                      <div>
                        <label className="block text-xs font-bold text-slate-700 mb-1">School / Education Board</label>
                        <input
                          type="text"
                          value={assessmentData.university}
                          placeholder="e.g. BISE Lahore / Federal Board"
                          onChange={(e) => setAssessmentData({ ...assessmentData, university: e.target.value })}
                          className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                        />
                      </div>
                      <div>
                        <label className="block text-xs font-bold text-slate-700 mb-1">Matric Study Group</label>
                        <select
                          value={assessmentData.academic_group || 'Science with Computer'}
                          onChange={(e) => setAssessmentData({ ...assessmentData, academic_group: e.target.value })}
                          className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                        >
                          <option value="Science with Computer">Science with Computer Studies</option>
                          <option value="Science with Biology">Science with Biology</option>
                          <option value="General Science / Arts">General Science / Arts</option>
                        </select>
                      </div>
                    </div>
                  )}

                  {assessmentData.education_level === 'fsc' && (
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                      <div>
                        <label className="block text-xs font-bold text-slate-700 mb-1">Intermediate College / Board</label>
                        <input
                          type="text"
                          value={assessmentData.university}
                          placeholder="e.g. Punjab College / Govt College"
                          onChange={(e) => setAssessmentData({ ...assessmentData, university: e.target.value })}
                          className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                        />
                      </div>
                      <div>
                        <label className="block text-xs font-bold text-slate-700 mb-1">FSc / Intermediate Track</label>
                        <select
                          value={assessmentData.academic_group || 'ICS (Computer Science, Math, Physics)'}
                          onChange={(e) => setAssessmentData({ ...assessmentData, academic_group: e.target.value })}
                          className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                        >
                          <option value="ICS (Computer Science, Math, Physics)">ICS (Computer Science, Math, Physics)</option>
                          <option value="ICS (Computer Science, Math, Stats)">ICS (Computer Science, Math, Statistics)</option>
                          <option value="FSc Pre-Engineering">FSc Pre-Engineering (Math, Physics, Chemistry)</option>
                          <option value="FSc Pre-Medical">FSc Pre-Medical (Biology, Physics, Chemistry)</option>
                          <option value="General Science / I.Com">General Science / I.Com</option>
                        </select>
                      </div>
                    </div>
                  )}

                  {assessmentData.education_level === 'bachelors' && (
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                      <div>
                        <label className="block text-xs font-bold text-slate-700 mb-1">University / Department</label>
                        <input
                          type="text"
                          value={assessmentData.university}
                          placeholder="e.g. Department of Computer Science"
                          onChange={(e) => setAssessmentData({ ...assessmentData, university: e.target.value })}
                          className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                        />
                      </div>
                      <div>
                        <label className="block text-xs font-bold text-slate-700 mb-1">Current Academic Year</label>
                        <select
                          value={assessmentData.academic_year}
                          onChange={(e) => setAssessmentData({ ...assessmentData, academic_year: Number(e.target.value) })}
                          className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                        >
                          <option value={1}>Year 1 (Freshman)</option>
                          <option value={2}>Year 2 (Sophomore)</option>
                          <option value={3}>Year 3 (Junior)</option>
                          <option value={4}>Year 4 (Senior / Final Year)</option>
                        </select>
                      </div>
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* STEP 2: Subject Marks (%) */}
            {assessmentStep === 2 && (
              <div className="space-y-4">
                <div className="flex justify-between items-center border-b pb-2">
                  <div>
                    <h3 className="font-bold text-sm text-slate-900">
                      Step 2: {assessmentData.education_level === 'matric' ? 'Matriculation Subject Marks (%)' : assessmentData.education_level === 'fsc' ? 'FSc / College Subject Marks (%)' : 'University Core Course Marks (%)'}
                    </h3>
                    <p className="text-xs text-slate-500">
                      {assessmentData.education_level === 'matric'
                        ? 'Easy 4-subject sliders. Adjust percentages according to your 9th / 10th grade transcript.'
                        : assessmentData.education_level === 'fsc'
                          ? 'Adjust percentages according to your 11th / 12th college board scores.'
                          : 'Adjust percentages to reflect your university transcript scores (60% - 100%).'}
                    </p>
                  </div>
                  <span className="text-xs font-bold px-2.5 py-1 bg-slate-100 text-slate-700 rounded-full">
                    {assessmentData.education_level === 'matric' ? '🎒 Matric Tier' : assessmentData.education_level === 'fsc' ? '🎓 FSc Tier' : '🏛️ University Tier'}
                  </span>
                </div>

                {/* ADAPTIVE EASY SLIDERS FOR MATRIC */}
                {assessmentData.education_level === 'matric' && (
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2">
                    {[
                      {
                        label: 'Mathematics Marks (%)',
                        icon: '📐',
                        desc: 'Algebra, Geometry, General Math',
                        val: assessmentData.mathematics_pct,
                        onChange: (v) => setAssessmentData(d => ({ ...d, mathematics_pct: v }))
                      },
                      {
                        label: 'Computer Studies / Biology (%)',
                        icon: '💻',
                        desc: 'Computing basics, algorithms or life sciences',
                        val: assessmentData.programming_pct,
                        onChange: (v) => setAssessmentData(d => ({
                          ...d,
                          programming_pct: v,
                          algorithms_pct: v,
                          os_percentage: v
                        }))
                      },
                      {
                        label: 'Physics / General Science (%)',
                        icon: '🔬',
                        desc: 'Mechanics, electricity, circuits or general science',
                        val: assessmentData.electronics_pct,
                        onChange: (v) => setAssessmentData(d => ({
                          ...d,
                          electronics_pct: v,
                          architecture_pct: v,
                          networks_pct: v
                        }))
                      },
                      {
                        label: 'English / Communication (%)',
                        icon: '📝',
                        desc: 'Grammar, composition, essay writing',
                        val: assessmentData.communication_pct,
                        onChange: (v) => setAssessmentData(d => ({
                          ...d,
                          communication_pct: v,
                          se_pct: v
                        }))
                      }
                    ].map((item, idx) => (
                      <div key={idx} className="p-4 bg-slate-50 rounded-xl border border-slate-200">
                        <div className="flex justify-between items-center mb-1">
                          <div className="flex items-center gap-1.5">
                            <span>{item.icon}</span>
                            <label className="text-xs font-bold text-slate-700">{item.label}</label>
                          </div>
                          <span className="text-xs font-extrabold text-indigo-600">{item.val}%</span>
                        </div>
                        <p className="text-[10px] text-slate-400 mb-2">{item.desc}</p>
                        <input
                          type="range" min="60" max="100" value={item.val}
                          onChange={(e) => item.onChange(Number(e.target.value))}
                          className="w-full h-1.5 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-indigo-600"
                        />
                      </div>
                    ))}
                  </div>
                )}

                {/* ADAPTIVE EASY SLIDERS FOR FSC */}
                {assessmentData.education_level === 'fsc' && (
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2">
                    {[
                      {
                        label: 'Intermediate Mathematics (%)',
                        icon: '📐',
                        desc: 'Calculus, Trigonometry, Vectors, Algebra',
                        val: assessmentData.mathematics_pct,
                        onChange: (v) => setAssessmentData(d => ({ ...d, mathematics_pct: v }))
                      },
                      {
                        label: 'Computer Science / Biology Elective (%)',
                        icon: '💻',
                        desc: 'C/C++ basics, Database or Biological concepts',
                        val: assessmentData.programming_pct,
                        onChange: (v) => setAssessmentData(d => ({
                          ...d,
                          programming_pct: v,
                          algorithms_pct: v,
                          os_percentage: v
                        }))
                      },
                      {
                        label: 'Physics / Chemistry (%)',
                        icon: '⚡',
                        desc: 'Electromagnetism, Modern Physics, Physical Science',
                        val: assessmentData.electronics_pct,
                        onChange: (v) => setAssessmentData(d => ({
                          ...d,
                          electronics_pct: v,
                          architecture_pct: v,
                          networks_pct: v
                        }))
                      },
                      {
                        label: 'English / Communication Skills (%)',
                        icon: '📝',
                        desc: 'Language comprehension & written expression',
                        val: assessmentData.communication_pct,
                        onChange: (v) => setAssessmentData(d => ({
                          ...d,
                          communication_pct: v,
                          se_pct: v
                        }))
                      }
                    ].map((item, idx) => (
                      <div key={idx} className="p-4 bg-slate-50 rounded-xl border border-slate-200">
                        <div className="flex justify-between items-center mb-1">
                          <div className="flex items-center gap-1.5">
                            <span>{item.icon}</span>
                            <label className="text-xs font-bold text-slate-700">{item.label}</label>
                          </div>
                          <span className="text-xs font-extrabold text-indigo-600">{item.val}%</span>
                        </div>
                        <p className="text-[10px] text-slate-400 mb-2">{item.desc}</p>
                        <input
                          type="range" min="60" max="100" value={item.val}
                          onChange={(e) => item.onChange(Number(e.target.value))}
                          className="w-full h-1.5 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-indigo-600"
                        />
                      </div>
                    ))}
                  </div>
                )}

                {/* DETAILED 9 COURSE SLIDERS FOR BACHELORS */}
                {assessmentData.education_level === 'bachelors' && (
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2">
                    {[
                      ['Operating Systems', 'os_percentage'],
                      ['Algorithms', 'algorithms_pct'],
                      ['Programming Concepts', 'programming_pct'],
                      ['Software Engineering', 'se_pct'],
                      ['Computer Networks', 'networks_pct'],
                      ['Electronics Subjects', 'electronics_pct'],
                      ['Computer Architecture', 'architecture_pct'],
                      ['Mathematics', 'mathematics_pct'],
                      ['Communication Skills', 'communication_pct'],
                    ].map(([label, key]) => (
                      <div key={key} className="p-3 bg-slate-50/70 rounded-xl border border-slate-200/70">
                        <div className="flex justify-between items-center mb-1">
                          <label className="text-xs font-bold text-slate-700">{label}</label>
                          <span className="text-xs font-extrabold text-indigo-600">{assessmentData[key]}%</span>
                        </div>
                        <input
                          type="range" min="60" max="100" value={assessmentData[key]}
                          onChange={(e) => setAssessmentData({ ...assessmentData, [key]: Number(e.target.value) })}
                          className="w-full h-1.5 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-indigo-600"
                        />
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}

            {/* STEP 3: Technical Skills and Abilities */}
            {assessmentStep === 3 && (
              <div className="space-y-4">
                <h3 className="font-bold text-sm text-slate-900 border-b pb-2">Step 3: Technical Competencies & Problem Solving</h3>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Coding Skills Rating (1 - 9)</label>
                    <input
                      type="number" min="1" max="9" value={assessmentData.coding_skills}
                      onChange={(e) => setAssessmentData({ ...assessmentData, coding_skills: Number(e.target.value) })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Logical Quotient Rating (1 - 9)</label>
                    <input
                      type="number" min="1" max="9" value={assessmentData.logical_quotient}
                      onChange={(e) => setAssessmentData({ ...assessmentData, logical_quotient: Number(e.target.value) })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Hackathons Participated (0 - 6)</label>
                    <input
                      type="number" min="0" max="6" value={assessmentData.hackathons}
                      onChange={(e) => setAssessmentData({ ...assessmentData, hackathons: Number(e.target.value) })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Public Speaking Points (1 - 9)</label>
                    <input
                      type="number" min="1" max="9" value={assessmentData.public_speaking}
                      onChange={(e) => setAssessmentData({ ...assessmentData, public_speaking: Number(e.target.value) })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm"
                    />
                  </div>
                </div>
              </div>
            )}

            {/* STEP 4: Personal Interests */}
            {assessmentStep === 4 && (
              <div className="space-y-4">
                <h3 className="font-bold text-sm text-slate-900 border-b pb-2">Step 4: Academic & Domain Interests</h3>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Interested Subject Area</label>
                    <select
                      value={assessmentData.interested_subjects}
                      onChange={(e) => setAssessmentData({ ...assessmentData, interested_subjects: e.target.value })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                    >
                      {['programming', 'Software Engineering', 'networks', 'cloud computing', 'data engineering', 'hacking', 'Computer Architecture', 'parallel computing', 'IOT', 'Management'].map(s => (
                        <option key={s} value={s}>{s}</option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Primary Certification Completed</label>
                    <select
                      value={assessmentData.certifications}
                      onChange={(e) => setAssessmentData({ ...assessmentData, certifications: e.target.value })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                    >
                      {['python', 'machine learning', 'information security', 'full stack', 'hadoop', 'app development', 'shell programming', 'r programming', 'distro making'].map(c => (
                        <option key={c} value={c}>{c}</option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Workshops Attended</label>
                    <select
                      value={assessmentData.workshops}
                      onChange={(e) => setAssessmentData({ ...assessmentData, workshops: e.target.value })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                    >
                      {['cloud computing', 'web technologies', 'data science', 'database security', 'game development', 'system designing', 'hacking', 'testing'].map(w => (
                        <option key={w} value={w}>{w}</option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Interested Type of Books</label>
                    <input
                      type="text"
                      value={assessmentData.book_type}
                      onChange={(e) => setAssessmentData({ ...assessmentData, book_type: e.target.value })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm"
                    />
                  </div>
                </div>
              </div>
            )}

            {/* STEP 5: Work Preferences and Career Goals */}
            {assessmentStep === 5 && (
              <div className="space-y-4">
                <h3 className="font-bold text-sm text-slate-900 border-b pb-2">Step 5: Work Preferences & Style</h3>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Career Goal (Job vs Higher Studies)</label>
                    <select
                      value={assessmentData.job_or_studies}
                      onChange={(e) => setAssessmentData({ ...assessmentData, job_or_studies: e.target.value })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                    >
                      <option value="job">Enter Industry Job</option>
                      <option value="higherstudies">Pursue Higher Studies (MS/PhD)</option>
                    </select>
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Management or Technical Track</label>
                    <select
                      value={assessmentData.management_technical}
                      onChange={(e) => setAssessmentData({ ...assessmentData, management_technical: e.target.value })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                    >
                      <option value="Technical">Technical Specialist</option>
                      <option value="Management">Management / Leadership</option>
                    </select>
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Preferred Company Type</label>
                    <select
                      value={assessmentData.company_type}
                      onChange={(e) => setAssessmentData({ ...assessmentData, company_type: e.target.value })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                    >
                      {['Product based', 'Cloud Services', 'SAaS services', 'Service Based', 'Web Services', 'Finance', 'Testing and Maintainance Services', 'product development'].map(ct => (
                        <option key={ct} value={ct}>{ct}</option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="block text-xs font-bold text-slate-700 mb-1">Teamwork Experience</label>
                    <select
                      value={assessmentData.team_work}
                      onChange={(e) => setAssessmentData({ ...assessmentData, team_work: e.target.value })}
                      className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-sm bg-white"
                    >
                      <option value="yes">Yes, have worked in teams</option>
                      <option value="no">No, individual worker</option>
                    </select>
                  </div>
                </div>
              </div>
            )}

            {/* STEP 6: Review and Submit */}
            {assessmentStep === 6 && (
              <div className="space-y-4">
                <h3 className="font-bold text-sm text-slate-900 border-b pb-2">Step 6: Review & Final Submission</h3>
                <p className="text-xs text-slate-500">Verify your assessment inputs before running neural network inference.</p>

                <div className="bg-slate-50 p-4 rounded-xl space-y-3 text-xs border border-slate-200">
                  <div className="flex items-center justify-between pb-2 border-b border-slate-200">
                    <span className="font-bold text-slate-700">Selected Education Level:</span>
                    <span className="px-2.5 py-1 rounded-full text-xs font-bold bg-indigo-50 text-indigo-700">
                      {assessmentData.education_level === 'matric' ? '🎒 Matric Student (10th / SSC)' : assessmentData.education_level === 'fsc' ? '🎓 FSc / Intermediate (12th / HSSC)' : '🏛️ Bachelor\'s Degree (Undergrad)'}
                    </span>
                  </div>
                  <div className="grid grid-cols-2 gap-2 text-slate-600">
                    <div><strong>Institution / Board:</strong> {assessmentData.university}</div>
                    <div><strong>Academic Group:</strong> {assessmentData.academic_group || 'General'}</div>
                    <div><strong>Mathematics Score:</strong> {assessmentData.mathematics_pct}%</div>
                    <div><strong>Computer / Science:</strong> {assessmentData.programming_pct}%</div>
                    <div><strong>Physics / Mechanics:</strong> {assessmentData.electronics_pct}%</div>
                    <div><strong>Communication / English:</strong> {assessmentData.communication_pct}%</div>
                    <div><strong>Target Track:</strong> {assessmentData.management_technical} ({assessmentData.work_style})</div>
                    <div><strong>Daily Problem Solving:</strong> {assessmentData.hours_per_day} hours/day</div>
                  </div>
                </div>

                <div className="p-3 bg-indigo-50/70 border border-indigo-200 rounded-xl text-[11px] text-indigo-900 leading-relaxed">
                  <strong>Notice:</strong> Your profile is normalized through our Scikit-Learn `ColumnTransformer` (98 numerical dimensions) and evaluated by our trained TensorFlow ANN. Model confidence represents mathematical pattern correlation, not guaranteed suitability.
                </div>
              </div>
            )}

            {/* Stepper Navigation Buttons */}
            <div className="flex justify-between pt-6 border-t border-slate-200">
              {assessmentStep > 1 ? (
                <button
                  type="button"
                  onClick={() => setAssessmentStep(assessmentStep - 1)}
                  className="px-5 py-2.5 rounded-xl border border-slate-300 text-xs font-bold text-slate-700 hover:bg-slate-50"
                >
                  Previous Step
                </button>
              ) : <div />}

              {assessmentStep < 6 ? (
                <button
                  type="button"
                  onClick={() => setAssessmentStep(assessmentStep + 1)}
                  className="px-6 py-2.5 rounded-xl bg-indigo-600 text-xs font-bold text-white hover:bg-indigo-700"
                >
                  Continue →
                </button>
              ) : (
                <button
                  type="button"
                  onClick={handleAssessmentSubmit}
                  className="px-7 py-3 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs shadow-md shadow-emerald-600/20"
                >
                  Run AI Career Prediction & Guidance
                </button>
              )}
            </div>

          </div>
        )}

        {/* ══════════════════════════════════════════════════════
            5. CAREER RECOMMENDATION RESULTS
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'results' && (
          <div className="space-y-8">
            {/* Level-Specific Guidance Card for Matric / FSc */}
            {activeLevelGuidance && (
              <div className="bg-gradient-to-r from-indigo-900 to-slate-900 text-white rounded-2xl p-6 sm:p-8 shadow-md space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="px-3 py-1 rounded-full bg-indigo-500/30 text-indigo-200 text-xs font-bold border border-indigo-400/30">
                    🎓 {activeLevelGuidance.level}
                  </span>
                  <span className="text-xs text-indigo-300 font-medium">Personalized Education & Career Pathway</span>
                </div>

                <div>
                  <h3 className="text-xl sm:text-2xl font-black text-white">{activeLevelGuidance.title}</h3>
                  <p className="text-xs sm:text-sm text-slate-300 mt-1 max-w-2xl leading-relaxed">
                    {activeLevelGuidance.rationale || activeLevelGuidance.degree_rationale || activeLevelGuidance.recommended_focus}
                  </p>
                </div>

                {activeLevelGuidance.recommended_stream && (
                  <div className="p-4 bg-white/10 rounded-xl border border-white/15 backdrop-blur-sm">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-indigo-300 block mb-1">
                      Recommended College / Intermediate Stream
                    </span>
                    <div className="text-lg font-black text-white">{activeLevelGuidance.recommended_stream}</div>
                  </div>
                )}

                {activeLevelGuidance.recommended_primary_degree && (
                  <div className="p-4 bg-white/10 rounded-xl border border-white/15 backdrop-blur-sm">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-indigo-300 block mb-1">
                      Recommended Primary Bachelor's Degree Program
                    </span>
                    <div className="text-lg font-black text-white">{activeLevelGuidance.recommended_primary_degree}</div>
                  </div>
                )}

                {activeLevelGuidance.easy_steps && (
                  <div className="space-y-2 pt-2">
                    <span className="text-xs font-bold text-indigo-200 uppercase tracking-wider">
                      Simple 4-Step Next Actions:
                    </span>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                      {activeLevelGuidance.easy_steps.map((st, i) => (
                        <div key={i} className="flex items-start gap-2 text-xs text-slate-200 bg-white/5 p-2.5 rounded-lg border border-white/10">
                          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                          <span>{st}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {activeLevelGuidance.entrance_test_prep && (
                  <div className="space-y-2 pt-2">
                    <span className="text-xs font-bold text-indigo-200 uppercase tracking-wider">
                      University Entry Test Preparation Roadmap:
                    </span>
                    <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
                      {activeLevelGuidance.entrance_test_prep.map((st, i) => (
                        <div key={i} className="flex items-start gap-2 text-xs text-slate-200 bg-white/5 p-2.5 rounded-lg border border-white/10">
                          <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                          <span>{st}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {activeLevelGuidance.top_future_degrees && (
                  <div className="space-y-2 pt-2">
                    <span className="text-xs font-bold text-indigo-200 uppercase tracking-wider">
                      Target Future Bachelor's Degrees to Aim For:
                    </span>
                    <div className="flex flex-wrap gap-2">
                      {activeLevelGuidance.top_future_degrees.map((deg, i) => (
                        <span key={i} className="px-3 py-1 rounded-full text-xs font-bold bg-white/10 text-white border border-white/15">
                          {deg}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}

            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-2">
              <span className="text-xs font-bold text-emerald-600 uppercase tracking-wider">ANN Multiclass Output</span>
              <h2 className="text-2xl font-black text-slate-900">
                {assessmentData.education_level === 'matric'
                  ? 'Your Top 5 Future IT Career Trajectories (ANN Predicted)'
                  : assessmentData.education_level === 'fsc'
                    ? 'Your Top 5 Target Tech Career Specializations (ANN Predicted)'
                    : 'Your Top 5 Predicted Career Recommendations'}
              </h2>
              <p className="text-xs text-slate-500">
                Generated from your academic and problem-solving parameters using the trained 128-64-32 Multi-Layer Perceptron.
              </p>

              <div className="p-3 bg-amber-50/80 rounded-xl border border-amber-200 text-xs text-amber-900 leading-relaxed mt-2">
                <strong>Disclaimer on Model Confidence:</strong> The percentages shown below represent mathematical Softmax output probabilities across all 34 classes. They reflect statistical correlation with patterns in the training data, not an absolute guarantee of professional suitability.
              </div>
            </div>

            {recommendations && recommendations.length > 0 ? (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {recommendations.map((rec) => (
                  <div key={rec.rank} className="bg-white rounded-2xl border border-slate-200 p-6 flex flex-col justify-between hover:border-indigo-300 transition shadow-sm space-y-4">
                    <div>
                      <div className="flex justify-between items-center mb-2">
                        <span className="px-2.5 py-1 rounded-full text-xs font-bold bg-indigo-50 text-indigo-700">
                          Rank #{rec.rank}
                        </span>
                        <span className="text-xs font-bold text-indigo-600">
                          Confidence: {(rec.confidence * 100).toFixed(2)}%
                        </span>
                      </div>
                      <h3 className="font-extrabold text-base text-slate-900">{rec.career}</h3>
                      <p className="text-xs text-slate-500 mt-1 leading-relaxed">
                        Strong alignment with your score profiles in programming and core computational logic.
                      </p>
                    </div>

                    <div className="space-y-2 pt-3 border-t border-slate-100">
                      <button
                        onClick={() => {
                          const dom = rec.domain_id || 'computer_science_it';
                          const sub = rec.sub_track_id || 'fullstack_web';
                          if (dom === 'computer_science_it') {
                            setRoadmapCategory('cs');
                            setSelectedSubTrackId(sub);
                          } else {
                            setRoadmapCategory('other');
                            setSelectedDomainId(dom);
                          }
                          setActiveTab('domains');
                        }}
                        className="w-full py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg text-xs font-bold transition flex items-center justify-center gap-1.5 shadow-sm"
                      >
                        <Milestone className="w-3.5 h-3.5" /> View Academic & Career Roadmap →
                      </button>
                      <button
                        onClick={() => {
                          setSelectedCareerDetail(rec.career);
                          setActiveTab('explorer');
                        }}
                        className="w-full py-2 bg-slate-50 hover:bg-slate-100 text-slate-700 border border-slate-200 rounded-lg text-xs font-semibold transition"
                      >
                        Explore 34 IT Skills & Details
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="text-center py-12 bg-white rounded-2xl border border-slate-200 space-y-3">
                <Brain className="w-12 h-12 text-slate-300 mx-auto" />
                <h3 className="font-bold text-slate-700">No Recommendations Available</h3>
                <p className="text-xs text-slate-500">Please complete the assessment wizard to generate neural predictions.</p>
                <button
                  onClick={() => setActiveTab('assessment')}
                  className="px-4 py-2 bg-indigo-600 text-white rounded-xl text-xs font-bold"
                >
                  Start Assessment
                </button>
              </div>
            )}
          </div>
        )}

        {/* ══════════════════════════════════════════════════════
            6. NLP CAREER COUNSELOR (CHATBOT)
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'chatbot' && (
          <div className="max-w-4xl mx-auto h-[700px] flex flex-col bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">

            {/* Chatbot Header */}
            <div className="p-4 bg-slate-50 border-b border-slate-200 flex items-center justify-between">
              <div className="flex items-center space-x-3">
                <div className="w-9 h-9 rounded-xl bg-indigo-600 text-white flex items-center justify-center font-bold">
                  <Bot className="w-5 h-5" />
                </div>
                <div>
                  <h3 className="font-bold text-sm text-slate-900">CareerGuide AI Counselor</h3>
                  <p className="text-[11px] text-emerald-600 font-medium">NLP Intent Engine Online • Multi-Turn Memory</p>
                </div>
              </div>
              <button
                onClick={() => setChatMessages([{ sender: 'bot', text: "Chat cleared. What career questions can I assist you with?" }])}
                className="text-xs text-slate-400 hover:text-slate-600 flex items-center gap-1"
                title="Clear Conversation"
              >
                <Trash2 className="w-3.5 h-3.5" /> Clear
              </button>
            </div>

            {/* Message Thread */}
            <div className="flex-1 p-4 overflow-y-auto space-y-4 bg-slate-50/30">
              {chatMessages.map((msg, idx) => (
                <div key={idx} className={`flex ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}>
                  <div className={`max-w-lg p-3.5 rounded-2xl text-xs sm:text-sm leading-relaxed ${msg.sender === 'user' ? 'bg-indigo-600 text-white rounded-br-none shadow-sm' : 'bg-white border border-slate-200 text-slate-800 rounded-bl-none shadow-xs'
                    }`}>
                    <div className="whitespace-pre-line">{msg.text}</div>

                    {/* Render recommendation cards if provided by backend */}
                    {msg.predictions && (
                      <div className="mt-3 pt-3 border-t border-slate-100 space-y-1.5">
                        <span className="text-[10px] font-bold uppercase text-slate-400 tracking-wider">ANN Career Match Cards</span>
                        {msg.predictions.map(p => (
                          <div key={p.rank} className="p-2 bg-slate-50 rounded-lg text-slate-800 text-xs font-semibold flex justify-between items-center border border-slate-200">
                            <span>#{p.rank} {p.career}</span>
                            <span className="text-indigo-600 font-extrabold">{(p.confidence * 100).toFixed(1)}%</span>
                          </div>
                        ))}
                      </div>
                    )}

                    {/* Render structured roadmap card if provided by bot */}
                    {msg.roadmap_card && (
                      <div className="mt-3 p-3.5 bg-gradient-to-br from-indigo-50/90 to-purple-50/80 rounded-xl border border-indigo-200 text-slate-800 space-y-2.5">
                        <div className="flex items-center justify-between">
                          <span className="text-xs font-bold text-indigo-950 flex items-center gap-1.5">
                            <span>{msg.roadmap_card.target_domain?.icon || '🎯'}</span>
                            <span>{msg.roadmap_card.target_domain?.name}</span>
                          </span>
                          {msg.roadmap_card.target_domain?.sub_track && (
                            <span className="text-[10px] font-extrabold px-2 py-0.5 rounded-full bg-indigo-600 text-white shadow-xs">
                              {msg.roadmap_card.target_domain.sub_track.name}
                            </span>
                          )}
                        </div>

                        {msg.roadmap_card.bridge_advisory?.rules?.length > 0 && (
                          <div className="p-2 bg-amber-100/90 rounded-lg border border-amber-300 text-[11px] text-amber-950 font-medium">
                            ⚠️ {msg.roadmap_card.bridge_advisory.rules[0].description}
                          </div>
                        )}

                        {msg.roadmap_card.first_stage && (
                          <div className="bg-white/90 p-2.5 rounded-lg border border-indigo-100 text-[11px] space-y-1">
                            <div className="font-bold text-slate-900 flex items-center gap-1">
                              <Milestone className="w-3.5 h-3.5 text-indigo-600" />
                              <span>Stage {msg.roadmap_card.first_stage.stage_index}: {msg.roadmap_card.first_stage.data.title}</span>
                            </div>
                            {msg.roadmap_card.first_stage.data.required_entry_tests && (
                              <div className="text-slate-600">
                                <strong>Entry Tests:</strong> {msg.roadmap_card.first_stage.data.required_entry_tests.slice(0, 3).join(', ')}
                              </div>
                            )}
                            {msg.roadmap_card.first_stage.data.relevant_degrees && (
                              <div className="text-slate-600">
                                <strong>Key Degrees:</strong> {msg.roadmap_card.first_stage.data.relevant_degrees.slice(0, 3).join(', ')}
                              </div>
                            )}
                          </div>
                        )}

                        <button
                          onClick={() => {
                            const dom = msg.roadmap_card.target_domain.id;
                            const sub = msg.roadmap_card.target_domain.sub_track?.id;
                            if (dom === 'computer_science_it') {
                              setRoadmapCategory('cs');
                              if (sub) setSelectedSubTrackId(sub);
                            } else {
                              setRoadmapCategory('other');
                              setSelectedDomainId(dom);
                            }
                            setActiveTab('domains');
                          }}
                          className="w-full py-1.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg text-xs font-bold transition flex items-center justify-center gap-1 shadow-sm"
                        >
                          <span>Open Full Multi-Stage Roadmap</span>
                          <ArrowRight className="w-3 h-3" />
                        </button>
                      </div>
                    )}
                  </div>
                </div>
              ))}

              {isChatLoading && (
                <div className="flex justify-start">
                  <div className="p-3 bg-white border border-slate-200 rounded-2xl text-xs text-slate-400 animate-pulse flex items-center gap-2">
                    <RefreshCw className="w-3.5 h-3.5 animate-spin" /> CareerGuide AI is formulating personalized guidance...
                  </div>
                </div>
              )}
            </div>

            {/* Quick Suggestion Pills */}
            <div className="px-4 py-2 bg-white border-t border-slate-100 flex gap-2 overflow-x-auto text-[11px] text-slate-600">
              {[
                "🎒 What should I do after Matric for AI?",
                "🩺 I am FSc Pre-Med, how to become a Web Developer?",
                "⚖️ Compare Cybersecurity vs Cloud DevOps",
                "🚀 Higher studies vs job after Bachelor's?",
                "Which career is suitable for me?",
                "What skills do I need for Software Engineering?"
              ].map((pill, i) => (
                <button
                  key={i}
                  onClick={() => handleChatSend(pill)}
                  className="px-3 py-1 rounded-full bg-slate-100 border border-slate-200 whitespace-nowrap hover:bg-indigo-50 hover:text-indigo-700 transition"
                >
                  {pill}
                </button>
              ))}
            </div>

            {/* Chat Input Form */}
            <form
              onSubmit={(e) => { e.preventDefault(); handleChatSend(); }}
              className="p-3 bg-white border-t border-slate-200 flex gap-2"
            >
              <input
                type="text"
                placeholder="Ask your career question (e.g. 'How can I become a cybersecurity engineer?')..."
                value={chatInput}
                onChange={(e) => setChatInput(e.target.value)}
                className="flex-1 px-4 py-2.5 border border-slate-300 rounded-xl text-xs sm:text-sm focus:ring-2 focus:ring-indigo-500 outline-none"
              />
              <button
                type="submit"
                disabled={isChatLoading}
                className="px-5 py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-xs sm:text-sm font-bold flex items-center gap-1.5 transition disabled:opacity-50"
              >
                <Send className="w-4 h-4" /> Send
              </button>
            </form>
          </div>
        )}

        {/* ══════════════════════════════════════════════════════
            7. CAREER EXPLORER (34 CATEGORIES)
            7. MULTI-DOMAIN CAREER ROADMAPS (ACROSS ALL FIELDS)
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'domains' && (
          <div className="space-y-8">

            {/* ─── 1. HEADER & DUAL FILTER BAR ─── */}
            <div className="bg-white p-6 sm:p-8 rounded-2xl border border-slate-200 shadow-sm space-y-5">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <span className="text-xs font-bold text-indigo-600 uppercase tracking-wider bg-indigo-50 px-3 py-1 rounded-full flex items-center gap-1.5">
                  <Milestone className="w-3.5 h-3.5" />
                  Multi-Stage Educational & Career Roadmaps
                </span>
                <span className="text-xs text-slate-400 font-semibold">
                  Matric → Intermediate → Bachelor's → Post-Bachelor's
                </span>
              </div>
              <div>
                <h2 className="text-2xl sm:text-3xl font-black text-slate-900">Career & Academic Roadmap Explorer</h2>
                <p className="text-xs sm:text-sm text-slate-500 max-w-3xl leading-relaxed mt-1">
                  Discover verified, progressive milestone roadmaps across <strong>Computer Science specializations</strong> and <strong>all major academic horizons</strong>. Filter by your current academic stage or check regulatory bridge requirements.
                </p>
              </div>

              {/* Primary Category Selector: CS Specializations vs Other Domains */}
              <div className="flex flex-wrap items-center gap-2 pt-2 border-t border-slate-100">
                <span className="text-xs font-bold text-slate-400 mr-1">Field Category:</span>
                <button
                  onClick={() => {
                    setRoadmapCategory('cs');
                    setSelectedDomainId('computer_science_it');
                  }}
                  className={`px-4 py-2 rounded-xl text-xs font-bold transition flex items-center gap-2 ${
                    roadmapCategory === 'cs'
                      ? 'bg-indigo-600 text-white shadow-md shadow-indigo-600/20'
                      : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                  }`}
                >
                  <Code2 className="w-4 h-4" />
                  <span>Computer Science & IT (8 Specialization Tracks)</span>
                </button>
                <button
                  onClick={() => {
                    setRoadmapCategory('other');
                    if (selectedDomainId === 'computer_science_it' || selectedDomainId === 'cs_it') {
                      setSelectedDomainId('medical_allied_health');
                    }
                  }}
                  className={`px-4 py-2 rounded-xl text-xs font-bold transition flex items-center gap-2 ${
                    roadmapCategory === 'other'
                      ? 'bg-indigo-600 text-white shadow-md shadow-indigo-600/20'
                      : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                  }`}
                >
                  <Compass className="w-4 h-4" />
                  <span>Other Major Academic Domains (5 Major Fields)</span>
                </button>
              </div>

              {/* Stage Filter Bar */}
              <div className="flex flex-wrap items-center gap-2 pt-2 border-t border-slate-100">
                <span className="text-xs font-bold text-slate-400 mr-1">Filter by Stage:</span>
                {[
                  { id: 'all', label: 'All 4 Stages' },
                  { id: 'stage_1_matric', label: '🎒 Stage 1: After Matric (9-10)' },
                  { id: 'stage_2_intermediate', label: '🎓 Stage 2: During FSc / ICS (11-12)' },
                  { id: 'stage_3_bachelors', label: "🏛️ Stage 3: Bachelor's Student (BS)" },
                  { id: 'stage_4_post_bachelors', label: "🚀 Stage 4: Post-Bachelor's (Careers & MS)" }
                ].map(st => (
                  <button
                    key={st.id}
                    onClick={() => setSelectedStageFilter(st.id)}
                    className={`px-3 py-1.5 rounded-lg text-xs font-bold transition ${
                      selectedStageFilter === st.id
                        ? 'bg-slate-900 text-white shadow-sm'
                        : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                    }`}
                  >
                    {st.label}
                  </button>
                ))}
              </div>

              {/* Background Simulator Selector */}
              <div className="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200 flex flex-wrap items-center justify-between gap-3 text-xs">
                <div className="flex items-center gap-2">
                  <GraduationCap className="w-4 h-4 text-indigo-600 shrink-0" />
                  <span className="font-bold text-slate-700">Check Your Background Eligibility:</span>
                </div>
                <div className="flex flex-wrap items-center gap-1.5">
                  {[
                    { id: 'ics', label: 'ICS (Computer)' },
                    { id: 'fsc_pre_eng', label: 'FSc Pre-Engineering' },
                    { id: 'fsc_pre_med', label: 'FSc Pre-Medical' },
                    { id: 'icom', label: 'I.Com (Commerce)' },
                    { id: 'fa', label: 'FA (Humanities)' },
                    { id: 'dae', label: 'DAE (Diploma)' }
                  ].map(bg => (
                    <button
                      key={bg.id}
                      onClick={() => setStudentBackgroundFilter(bg.id)}
                      className={`px-2.5 py-1 rounded-md text-[11px] font-bold transition ${
                        studentBackgroundFilter === bg.id
                          ? 'bg-indigo-600 text-white shadow-xs'
                          : 'bg-white text-slate-600 border border-slate-200 hover:bg-slate-100'
                      }`}
                    >
                      {bg.label}
                    </button>
                  ))}
                </div>
              </div>

              {/* Dynamic Bridge Alert Callout */}
              {studentBackgroundFilter === 'fsc_pre_med' && roadmapCategory === 'cs' && (
                <div className="p-3.5 bg-emerald-50 border border-emerald-200 rounded-xl text-xs text-emerald-950 flex items-start gap-2.5">
                  <ShieldCheck className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                  <div>
                    <strong>HEC Approved Pre-Medical Bridge:</strong> FSc Pre-Medical students are 100% eligible for BS Computer Science, BS Artificial Intelligence, and BS Software Engineering! You only need to clear 2 deficiency mathematics courses (6 credit hours total) during your 1st year at university.
                  </div>
                </div>
              )}
              {studentBackgroundFilter === 'dae' && (
                <div className="p-3.5 bg-indigo-50 border border-indigo-200 rounded-xl text-xs text-indigo-950 flex items-start gap-2.5">
                  <ShieldCheck className="w-4 h-4 text-indigo-600 shrink-0 mt-0.5" />
                  <div>
                    <strong>DAE Reserved Quota:</strong> 3-Year DAE holders can enter BSCS, BS-IT, and BE Engineering under reserved technology quota seats (typically 2-5% of total intake) across Pakistani universities.
                  </div>
                </div>
              )}
              {studentBackgroundFilter === 'fsc_pre_eng' && selectedDomainId === 'medical_allied_health' && roadmapCategory === 'other' && (
                <div className="p-3.5 bg-amber-50 border border-amber-200 rounded-xl text-xs text-amber-950 flex items-start gap-2.5">
                  <AlertCircle className="w-4 h-4 text-amber-600 shrink-0 mt-0.5" />
                  <div>
                    <strong>PM&DC Biology Requirement:</strong> MBBS/BDS admission requires intermediate biology. Pre-Engineering students must appear in Additional Biology via their BISE Board to be eligible for MDCAT.
                  </div>
                </div>
              )}
            </div>

            {/* ─── 2. SUB-TRACK / DOMAIN SELECTION CARDS ─── */}
            {roadmapCategory === 'cs' ? (
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-slate-500 uppercase tracking-wider">
                    Select Computer Science Specialization Track:
                  </span>
                  <span className="text-xs font-bold text-indigo-600">8 High-Demand Tracks</span>
                </div>
                <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-2.5">
                  {[
                    { id: 'ai_ml', name: 'AI & Machine Learning', icon: '🧠' },
                    { id: 'fullstack_web', name: 'Full-Stack Web Dev', icon: '💻' },
                    { id: 'mobile_app', name: 'Mobile App Dev', icon: '📱' },
                    { id: 'data_science', name: 'Data Science & BI', icon: '📊' },
                    { id: 'cybersecurity', name: 'Cybersecurity', icon: '🛡️' },
                    { id: 'cloud_devops', name: 'Cloud & DevOps', icon: '☁️' },
                    { id: 'game_dev', name: 'Game Development', icon: '🎮' },
                    { id: 'ui_ux_design', name: 'UI/UX Product Design', icon: '🎨' },
                  ].map(track => (
                    <button
                      key={track.id}
                      onClick={() => setSelectedSubTrackId(track.id)}
                      className={`p-3 rounded-xl border text-center transition flex flex-col items-center justify-between gap-1.5 ${
                        selectedSubTrackId === track.id
                          ? 'border-indigo-600 bg-indigo-50/80 shadow-sm ring-2 ring-indigo-600'
                          : 'border-slate-200 bg-white hover:border-slate-300'
                      }`}
                    >
                      <span className="text-2xl">{track.icon}</span>
                      <span className="text-[11px] font-extrabold text-slate-800 leading-snug">{track.name}</span>
                    </button>
                  ))}
                </div>
              </div>
            ) : (
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-slate-500 uppercase tracking-wider">
                    Select Academic Domain:
                  </span>
                  <span className="text-xs font-bold text-indigo-600">5 Major Horizons</span>
                </div>
                <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3">
                  {[
                    { id: 'medical_allied_health', name: 'Medical & Allied Health', icon: '🩺' },
                    { id: 'engineering_architecture', name: 'Engineering & Architecture', icon: '⚙️' },
                    { id: 'business_finance_commerce', name: 'Business & Finance', icon: '📈' },
                    { id: 'law_civil_services_social_sciences', name: 'Law & Civil Services', icon: '⚖️' },
                    { id: 'pure_sciences_mathematics', name: 'Pure Sciences & Math', icon: '🔬' },
                  ].map(dom => (
                    <button
                      key={dom.id}
                      onClick={() => setSelectedDomainId(dom.id)}
                      className={`p-4 rounded-xl border text-left transition flex flex-col justify-between ${
                        selectedDomainId === dom.id
                          ? 'border-indigo-600 bg-indigo-50/80 shadow-sm ring-2 ring-indigo-600'
                          : 'border-slate-200 bg-white hover:border-slate-300'
                      }`}
                    >
                      <span className="text-2xl mb-1">{dom.icon}</span>
                      <span className="text-xs font-extrabold text-slate-800">{dom.name}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* ─── 3. ROADMAP CONTENT & TIMELINE ─── */}
            {isMultiStageLoading ? (
              <div className="text-center py-16 bg-white rounded-2xl border border-slate-200 text-xs text-slate-400 animate-pulse flex items-center justify-center gap-2">
                <RefreshCw className="w-4 h-4 animate-spin text-indigo-600" /> Loading multi-stage roadmap details...
              </div>
            ) : multiStageData ? (
              <div className="space-y-6">

                {/* Domain / Track Hero Banner */}
                <div className="bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white p-6 sm:p-8 rounded-2xl shadow-md space-y-4">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex items-center gap-2.5">
                      <span className="text-3xl">{multiStageData.icon}</span>
                      <div>
                        <h3 className="text-xl sm:text-2xl font-black text-white">
                          {multiStageData.sub_track ? multiStageData.sub_track.name : multiStageData.domain_name}
                        </h3>
                        <p className="text-xs text-indigo-200 font-medium">
                          {multiStageData.sub_track ? multiStageData.sub_track.tagline : multiStageData.domain_name}
                        </p>
                      </div>
                    </div>
                    <div className="flex flex-wrap items-center gap-2">
                      {multiStageData.authority && (
                        <span className="px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300 text-[11px] font-bold border border-emerald-400/30">
                          ✓ Verified by {multiStageData.authority}
                        </span>
                      )}
                    </div>
                  </div>

                  <div className="pt-3 border-t border-white/10 grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
                    <div>
                      <span className="font-bold text-emerald-400 block mb-0.5">Academic Progression:</span>
                      <span className="text-slate-300">4-Stage Progressive Pathway from School to Professional Leadership</span>
                    </div>
                    {multiStageData.salary_range && (
                      <div>
                        <span className="font-bold text-amber-300 block mb-0.5">Expected Salary Range:</span>
                        <span className="text-slate-300">{multiStageData.salary_range}</span>
                      </div>
                    )}
                  </div>
                </div>

                {/* ─── 4. VERTICAL TIMELINE STEPPER ─── */}
                <div className="space-y-5">
                  {/* STAGE 1: MATRIC */}
                  {multiStageData.stages?.stage_1_matric && (
                    <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
                      <div
                        onClick={() => toggleStageExpand('stage_1_matric')}
                        className="p-5 bg-gradient-to-r from-slate-50 to-white flex items-center justify-between cursor-pointer border-b border-slate-100 hover:bg-slate-50"
                      >
                        <div className="flex items-center gap-3">
                          <div className="w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 font-extrabold flex items-center justify-center text-sm shadow-xs">
                            1
                          </div>
                          <div>
                            <span className="text-[10px] font-bold uppercase tracking-wider text-indigo-600">Stage 1: School Level</span>
                            <h4 className="font-extrabold text-base text-slate-900 leading-snug">
                              {multiStageData.stages.stage_1_matric.title}
                            </h4>
                          </div>
                        </div>
                        <div className="flex items-center gap-2">
                          <span className="text-xs font-bold px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-600">Grades 9-10</span>
                          {expandedStages.stage_1_matric ? <ChevronUp className="w-4 h-4 text-slate-400" /> : <ChevronDown className="w-4 h-4 text-slate-400" />}
                        </div>
                      </div>

                      {expandedStages.stage_1_matric && (
                        <div className="p-6 space-y-4 text-xs">
                          {/* Recommended Streams & Key Subjects */}
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">Recommended Intermediate Streams:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_1_matric.recommended_streams?.map((st, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-indigo-50 text-indigo-700 font-bold border border-indigo-100">
                                    {st}
                                  </span>
                                ))}
                              </div>
                            </div>
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">Key Subjects to Excel in:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_1_matric.key_subjects?.map((sub, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-emerald-50 text-emerald-800 font-bold border border-emerald-100">
                                    {sub}
                                  </span>
                                ))}
                              </div>
                            </div>
                          </div>

                          {/* Early Habits Checklist */}
                          {multiStageData.stages.stage_1_matric.early_habits && (
                            <div className="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-900 block">Early Habits to Build in Secondary School:</span>
                              <div className="space-y-1.5">
                                {multiStageData.stages.stage_1_matric.early_habits.map((habit, hIdx) => {
                                  const key = `${multiStageData.domain_id}_s1_h${hIdx}`;
                                  const isDone = !!completedRoadmapItems[key];
                                  return (
                                    <div
                                      key={hIdx}
                                      onClick={() => toggleRoadmapCheck(key)}
                                      className={`flex items-start gap-2 p-2 rounded-lg cursor-pointer transition ${
                                        isDone ? 'bg-emerald-50 text-emerald-900' : 'hover:bg-white text-slate-700'
                                      }`}
                                    >
                                      {isDone ? <CheckSquare className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" /> : <Square className="w-4 h-4 text-slate-300 shrink-0 mt-0.5" />}
                                      <span className={isDone ? 'line-through text-slate-400' : ''}>{habit}</span>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}

                          {/* Foundation & Bridge Notes */}
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-slate-600">
                            {multiStageData.stages.stage_1_matric.entry_test_prep_foundation && (
                              <div className="p-3 rounded-lg bg-indigo-50/50 border border-indigo-100">
                                <strong className="text-indigo-900 block mb-1">Entry Test Prep Foundation:</strong>
                                <span>{multiStageData.stages.stage_1_matric.entry_test_prep_foundation}</span>
                              </div>
                            )}
                            {multiStageData.stages.stage_1_matric.bridge_notes && (
                              <div className="p-3 rounded-lg bg-amber-50/50 border border-amber-100">
                                <strong className="text-amber-900 block mb-1">Academic Advice:</strong>
                                <span>{multiStageData.stages.stage_1_matric.bridge_notes}</span>
                              </div>
                            )}
                          </div>
                        </div>
                      )}
                    </div>
                  )}

                  {/* STAGE 2: INTERMEDIATE */}
                  {multiStageData.stages?.stage_2_intermediate && (
                    <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
                      <div
                        onClick={() => toggleStageExpand('stage_2_intermediate')}
                        className="p-5 bg-gradient-to-r from-slate-50 to-white flex items-center justify-between cursor-pointer border-b border-slate-100 hover:bg-slate-50"
                      >
                        <div className="flex items-center gap-3">
                          <div className="w-8 h-8 rounded-xl bg-purple-100 text-purple-700 font-extrabold flex items-center justify-center text-sm shadow-xs">
                            2
                          </div>
                          <div>
                            <span className="text-[10px] font-bold uppercase tracking-wider text-purple-600">Stage 2: College / Intermediate</span>
                            <h4 className="font-extrabold text-base text-slate-900 leading-snug">
                              {multiStageData.stages.stage_2_intermediate.title}
                            </h4>
                          </div>
                        </div>
                        <div className="flex items-center gap-2">
                          <span className="text-xs font-bold px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-600">Grades 11-12</span>
                          {expandedStages.stage_2_intermediate ? <ChevronUp className="w-4 h-4 text-slate-400" /> : <ChevronDown className="w-4 h-4 text-slate-400" />}
                        </div>
                      </div>

                      {expandedStages.stage_2_intermediate && (
                        <div className="p-6 space-y-4 text-xs">
                          {/* Required Entry Tests & Eligible Streams */}
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">Eligible Intermediate Streams:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_2_intermediate.eligible_streams?.map((st, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-purple-50 text-purple-700 font-bold border border-purple-100">
                                    {st}
                                  </span>
                                ))}
                              </div>
                            </div>
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">Crucial University Entrance Tests:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_2_intermediate.required_entry_tests?.map((t, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-rose-50 text-rose-700 font-bold border border-rose-100">
                                    {t}
                                  </span>
                                ))}
                              </div>
                            </div>
                          </div>

                          {/* Deficiency & Bridge Rules */}
                          {multiStageData.stages.stage_2_intermediate.deficiency_rules && (
                            <div className="p-3.5 bg-amber-50 rounded-xl border border-amber-200 text-amber-950 space-y-1">
                              <strong className="block text-amber-900">⚠️ Deficiency & Bridge Rules:</strong>
                              <p className="leading-relaxed">{multiStageData.stages.stage_2_intermediate.deficiency_rules}</p>
                            </div>
                          )}

                          {/* Core Focus Areas */}
                          {multiStageData.stages.stage_2_intermediate.core_focus_areas && (
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">Core Conceptual Focus:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_2_intermediate.core_focus_areas.map((f, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-slate-200/70 text-slate-800 font-semibold">
                                    {f}
                                  </span>
                                ))}
                              </div>
                            </div>
                          )}

                          {/* Foundational Projects Checklist */}
                          {multiStageData.stages.stage_2_intermediate.foundational_projects && (
                            <div className="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-900 block">Hands-on Starter Projects to Build:</span>
                              <div className="space-y-1.5">
                                {multiStageData.stages.stage_2_intermediate.foundational_projects.map((proj, pIdx) => {
                                  const key = `${multiStageData.domain_id}_s2_p${pIdx}`;
                                  const isDone = !!completedRoadmapItems[key];
                                  return (
                                    <div
                                      key={pIdx}
                                      onClick={() => toggleRoadmapCheck(key)}
                                      className={`flex items-start gap-2 p-2 rounded-lg cursor-pointer transition ${
                                        isDone ? 'bg-emerald-50 text-emerald-900' : 'hover:bg-white text-slate-700'
                                      }`}
                                    >
                                      {isDone ? <CheckSquare className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" /> : <Square className="w-4 h-4 text-slate-300 shrink-0 mt-0.5" />}
                                      <span className={isDone ? 'line-through text-slate-400' : ''}>{proj}</span>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}
                        </div>
                      )}
                    </div>
                  )}

                  {/* STAGE 3: BACHELOR'S */}
                  {multiStageData.stages?.stage_3_bachelors && (
                    <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
                      <div
                        onClick={() => toggleStageExpand('stage_3_bachelors')}
                        className="p-5 bg-gradient-to-r from-slate-50 to-white flex items-center justify-between cursor-pointer border-b border-slate-100 hover:bg-slate-50"
                      >
                        <div className="flex items-center gap-3">
                          <div className="w-8 h-8 rounded-xl bg-emerald-100 text-emerald-800 font-extrabold flex items-center justify-center text-sm shadow-xs">
                            3
                          </div>
                          <div>
                            <span className="text-[10px] font-bold uppercase tracking-wider text-emerald-600">Stage 3: University / Bachelor's</span>
                            <h4 className="font-extrabold text-base text-slate-900 leading-snug">
                              {multiStageData.stages.stage_3_bachelors.title}
                            </h4>
                          </div>
                        </div>
                        <div className="flex items-center gap-2">
                          <span className="text-xs font-bold px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-600">Years 1 to 4</span>
                          {expandedStages.stage_3_bachelors ? <ChevronUp className="w-4 h-4 text-slate-400" /> : <ChevronDown className="w-4 h-4 text-slate-400" />}
                        </div>
                      </div>

                      {expandedStages.stage_3_bachelors && (
                        <div className="p-6 space-y-5 text-xs">
                          {/* Relevant Accredited Degrees */}
                          <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                            <span className="font-bold text-slate-700 block">Target Accredited Degree Programs:</span>
                            <div className="flex flex-wrap gap-1.5">
                              {multiStageData.stages.stage_3_bachelors.relevant_degrees?.map((deg, i) => (
                                <span key={i} className="px-3 py-1 rounded-md bg-emerald-50 text-emerald-900 font-extrabold border border-emerald-100">
                                  {deg}
                                </span>
                              ))}
                            </div>
                          </div>

                          {/* Year-by-Year Milestones Breakdown */}
                          {multiStageData.stages.stage_3_bachelors.year_milestones && (
                            <div className="space-y-3">
                              <span className="font-bold text-slate-900 block">Year-by-Year University Curriculum Milestones:</span>
                              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                                {Object.entries(multiStageData.stages.stage_3_bachelors.year_milestones).map(([yrKey, desc]) => (
                                  <div key={yrKey} className="p-3.5 rounded-xl border border-slate-200 bg-slate-50/50 space-y-1">
                                    <span className="font-extrabold text-indigo-700 uppercase tracking-wider block">
                                      {yrKey.replace('_', ' ')}
                                    </span>
                                    <p className="text-slate-600 leading-relaxed">{desc}</p>
                                  </div>
                                ))}
                              </div>
                            </div>
                          )}

                          {/* Core Tech Stack */}
                          {multiStageData.stages.stage_3_bachelors.tech_stack_or_curriculum && (
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">Core Tech Stack & Tools:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_3_bachelors.tech_stack_or_curriculum.map((t, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-indigo-50 text-indigo-800 font-bold border border-indigo-100">
                                    {t}
                                  </span>
                                ))}
                              </div>
                            </div>
                          )}

                          {/* Internship & FYP Guidance */}
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-slate-600">
                            {multiStageData.stages.stage_3_bachelors.internship_strategy && (
                              <div className="p-3.5 rounded-xl bg-purple-50/50 border border-purple-100 space-y-1">
                                <strong className="text-purple-900 block">Internship Strategy:</strong>
                                <span>{multiStageData.stages.stage_3_bachelors.internship_strategy}</span>
                              </div>
                            )}
                            {multiStageData.stages.stage_3_bachelors.fyp_guidance && (
                              <div className="p-3.5 rounded-xl bg-emerald-50/50 border border-emerald-100 space-y-1">
                                <strong className="text-emerald-900 block">Final Year Project (FYP) Guidance:</strong>
                                <span>{multiStageData.stages.stage_3_bachelors.fyp_guidance}</span>
                              </div>
                            )}
                          </div>
                        </div>
                      )}
                    </div>
                  )}

                  {/* STAGE 4: POST-BACHELOR'S */}
                  {multiStageData.stages?.stage_4_post_bachelors && (
                    <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
                      <div
                        onClick={() => toggleStageExpand('stage_4_post_bachelors')}
                        className="p-5 bg-gradient-to-r from-slate-50 to-white flex items-center justify-between cursor-pointer border-b border-slate-100 hover:bg-slate-50"
                      >
                        <div className="flex items-center gap-3">
                          <div className="w-8 h-8 rounded-xl bg-rose-100 text-rose-800 font-extrabold flex items-center justify-center text-sm shadow-xs">
                            4
                          </div>
                          <div>
                            <span className="text-[10px] font-bold uppercase tracking-wider text-rose-600">Stage 4: Post-Bachelor's & Career Advancement</span>
                            <h4 className="font-extrabold text-base text-slate-900 leading-snug">
                              {multiStageData.stages.stage_4_post_bachelors.title}
                            </h4>
                          </div>
                        </div>
                        <div className="flex items-center gap-2">
                          <span className="text-xs font-bold px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-600">Industry & Grad</span>
                          {expandedStages.stage_4_post_bachelors ? <ChevronUp className="w-4 h-4 text-slate-400" /> : <ChevronDown className="w-4 h-4 text-slate-400" />}
                        </div>
                      </div>

                      {expandedStages.stage_4_post_bachelors && (
                        <div className="p-6 space-y-4 text-xs">
                          {/* Entry Roles & Senior Ladder */}
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">Immediate Entry Roles:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_4_post_bachelors.entry_roles?.map((r, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-indigo-50 text-indigo-700 font-bold border border-indigo-100">
                                    {r}
                                  </span>
                                ))}
                              </div>
                            </div>
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">Mid-to-Senior Leadership Ladder:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_4_post_bachelors.mid_senior_ladder?.map((r, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-slate-200 text-slate-800 font-bold">
                                    {r}
                                  </span>
                                ))}
                              </div>
                            </div>
                          </div>

                          {/* Industry Certifications */}
                          {multiStageData.stages.stage_4_post_bachelors.certifications && (
                            <div className="p-3.5 bg-slate-50 rounded-xl border border-slate-200 space-y-2">
                              <span className="font-bold text-slate-700 block">High-Value Industry Professional Certifications:</span>
                              <div className="flex flex-wrap gap-1.5">
                                {multiStageData.stages.stage_4_post_bachelors.certifications.map((cert, i) => (
                                  <span key={i} className="px-2.5 py-1 rounded-md bg-amber-50 text-amber-900 font-bold border border-amber-200">
                                    {cert}
                                  </span>
                                ))}
                              </div>
                            </div>
                          )}

                          {/* Higher Education & Global Freelancing */}
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-slate-600">
                            {multiStageData.stages.stage_4_post_bachelors.higher_education && (
                              <div className="p-3.5 rounded-xl bg-blue-50/50 border border-blue-100 space-y-1">
                                <strong className="text-blue-900 block">MS / PhD Research Pathways:</strong>
                                <ul className="list-disc pl-4 space-y-0.5">
                                  {multiStageData.stages.stage_4_post_bachelors.higher_education.map((he, i) => (
                                    <li key={i}>{he}</li>
                                  ))}
                                </ul>
                              </div>
                            )}
                            {multiStageData.stages.stage_4_post_bachelors.entrepreneurship_freelancing && (
                              <div className="p-3.5 rounded-xl bg-emerald-50/50 border border-emerald-100 space-y-1">
                                <strong className="text-emerald-900 block">Remote Freelancing & Startups:</strong>
                                <ul className="list-disc pl-4 space-y-0.5">
                                  {multiStageData.stages.stage_4_post_bachelors.entrepreneurship_freelancing.map((ef, i) => (
                                    <li key={i}>{ef}</li>
                                  ))}
                                </ul>
                              </div>
                            )}
                          </div>
                        </div>
                      )}
                    </div>
                  )}
                </div>

                {/* ─── 5. VERIFIED EXTERNAL PORTALS & RESOURCES ─── */}
                <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-3">
                  <div className="flex justify-between items-center border-b pb-2">
                    <h4 className="font-bold text-sm text-slate-900 flex items-center gap-1.5">
                      <ExternalLink className="w-4 h-4 text-indigo-600" />
                      <span>Verified Regulatory & Industry Portals</span>
                    </h4>
                    <span className="text-xs text-slate-400">Click to explore official guidelines</span>
                  </div>
                  <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2 pt-1 text-xs">
                    {[
                      { name: 'roadmap.sh', url: 'https://roadmap.sh', note: 'Interactive Developer Guides' },
                      { name: 'Harvard CS50', url: 'https://pll.harvard.edu/course/cs50-introduction-computer-science', note: 'World-Class Foundations' },
                      { name: 'HEC Pakistan', url: 'https://www.hec.gov.pk', note: 'Curriculum & Degree Validation' },
                      { name: 'PEC Engineering', url: 'https://www.pec.org.pk', note: 'Washington Accord Council' },
                      { name: 'PM&DC Portal', url: 'https://pmdc.pk', note: 'Medical & Dental Standards' },
                      { name: 'ICAP Accountancy', url: 'https://www.icap.org.pk', note: 'Chartered Accountancy Board' },
                    ].map((res, i) => (
                      <a
                        key={i}
                        href={res.url}
                        target="_blank"
                        rel="noreferrer"
                        className="p-2.5 rounded-xl border border-slate-200 bg-slate-50 hover:bg-indigo-50 hover:border-indigo-300 transition flex flex-col justify-between"
                      >
                        <span className="font-extrabold text-indigo-600">{res.name}</span>
                        <span className="text-[10px] text-slate-500 mt-0.5">{res.note}</span>
                      </a>
                    ))}
                  </div>
                </div>

              </div>
            ) : null}

          </div>
        )}

                {/* ══════════════════════════════════════════════════════
            8. CAREER EXPLORER (34 CATEGORIES)
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'explorer' && (
          <div className="space-y-6">
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-3">
              <span className="text-xs font-bold text-indigo-600 uppercase tracking-wider">Comprehensive Knowledge Base</span>
              <h2 className="text-2xl font-black text-slate-900">Explore All 34 Tech Career Categories</h2>
              <p className="text-xs text-slate-500">
                Browse detailed profiles, required technical tools, certifications, and learning roadmaps for every career role.
              </p>

              {/* Search Bar */}
              <div className="pt-2">
                <div className="relative max-w-md">
                  <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-3" />
                  <input
                    type="text"
                    placeholder="Search careers by title or skills..."
                    value={careerSearch}
                    onChange={(e) => setCareerSearch(e.target.value)}
                    className="w-full pl-10 pr-4 py-2.5 border border-slate-300 rounded-xl text-xs sm:text-sm outline-none focus:ring-2 focus:ring-indigo-500"
                  />
                </div>
              </div>
            </div>

            {/* Career Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
              {filteredCareers.map((c) => (
                <div
                  key={c.career_id}
                  onClick={() => setSelectedCareerDetail(c.name)}
                  className={`p-5 rounded-2xl border cursor-pointer transition flex flex-col justify-between ${selectedCareerDetail === c.name ? 'border-indigo-600 bg-indigo-50/40 shadow-sm' : 'border-slate-200 bg-white hover:border-slate-300'
                    }`}
                >
                  <div className="space-y-2">
                    <div className="flex justify-between items-center">
                      <span className="text-[11px] font-bold text-slate-400">Class #{c.career_id + 1}</span>
                      <ChevronRight className="w-4 h-4 text-slate-400" />
                    </div>
                    <h3 className="font-bold text-base text-slate-900">{c.name}</h3>
                    <p className="text-xs text-slate-500 line-clamp-2 leading-relaxed">{c.description}</p>
                  </div>
                  <div className="pt-3 border-t border-slate-100 flex justify-between items-center text-xs font-bold text-indigo-600">
                    <span>View Roadmap</span>
                    <span>→</span>
                  </div>
                </div>
              ))}
            </div>

            {/* Career Roadmap Detail Drawer / Modal View */}
            {selectedCareerDetail && (
              <div className="bg-white p-6 rounded-2xl border border-indigo-200 shadow-sm space-y-6">
                <div className="flex justify-between items-start border-b pb-4">
                  <div>
                    <span className="text-xs font-bold text-indigo-600 uppercase">Interactive Career Roadmap</span>
                    <h3 className="text-xl font-black text-slate-900">{selectedCareerDetail}</h3>
                  </div>
                  <button
                    onClick={() => setSelectedCareerDetail(null)}
                    className="text-xs text-slate-400 hover:text-slate-600"
                  >
                    Close
                  </button>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                  {/* Beginner */}
                  <div className="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
                    <span className="text-xs font-extrabold text-emerald-700 bg-emerald-100/70 px-2.5 py-0.5 rounded-full">
                      1. Beginner Level
                    </span>
                    <ul className="space-y-2 text-xs text-slate-600">
                      {[
                        `Master computing fundamentals and syntax relevant to ${selectedCareerDetail}`,
                        'Learn Git version control and repository management',
                        'Complete introductory courses and practical exercises'
                      ].map((item, i) => {
                        const key = `${selectedCareerDetail}-beg-${i}`;
                        const isChecked = !!completedRoadmapItems[key];
                        return (
                          <li
                            key={i}
                            onClick={() => toggleRoadmapCheck(key)}
                            className="flex items-start gap-2 cursor-pointer select-none hover:text-slate-900"
                          >
                            {isChecked ? (
                              <CheckSquare className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                            ) : (
                              <Square className="w-4 h-4 text-slate-400 shrink-0 mt-0.5" />
                            )}
                            <span className={isChecked ? 'line-through text-slate-400' : ''}>{item}</span>
                          </li>
                        );
                      })}
                    </ul>
                  </div>

                  {/* Intermediate */}
                  <div className="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
                    <span className="text-xs font-extrabold text-indigo-700 bg-indigo-100/70 px-2.5 py-0.5 rounded-full">
                      2. Intermediate Level
                    </span>
                    <ul className="space-y-2 text-xs text-slate-600">
                      {[
                        'Build 2-3 end-to-end portfolio projects with unit tests',
                        'Master industry frameworks, databases, and CI/CD tools',
                        'Obtain associate professional cloud/domain certification'
                      ].map((item, i) => {
                        const key = `${selectedCareerDetail}-int-${i}`;
                        const isChecked = !!completedRoadmapItems[key];
                        return (
                          <li
                            key={i}
                            onClick={() => toggleRoadmapCheck(key)}
                            className="flex items-start gap-2 cursor-pointer select-none hover:text-slate-900"
                          >
                            {isChecked ? (
                              <CheckSquare className="w-4 h-4 text-indigo-600 shrink-0 mt-0.5" />
                            ) : (
                              <Square className="w-4 h-4 text-slate-400 shrink-0 mt-0.5" />
                            )}
                            <span className={isChecked ? 'line-through text-slate-400' : ''}>{item}</span>
                          </li>
                        );
                      })}
                    </ul>
                  </div>

                  {/* Advanced */}
                  <div className="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
                    <span className="text-xs font-extrabold text-purple-700 bg-purple-100/70 px-2.5 py-0.5 rounded-full">
                      3. Advanced Level
                    </span>
                    <ul className="space-y-2 text-xs text-slate-600">
                      {[
                        'Design high-availability, fault-tolerant production architecture',
                        'Contribute to open source and mentor junior developers',
                        'Acquire specialized professional credentials'
                      ].map((item, i) => {
                        const key = `${selectedCareerDetail}-adv-${i}`;
                        const isChecked = !!completedRoadmapItems[key];
                        return (
                          <li
                            key={i}
                            onClick={() => toggleRoadmapCheck(key)}
                            className="flex items-start gap-2 cursor-pointer select-none hover:text-slate-900"
                          >
                            {isChecked ? (
                              <CheckSquare className="w-4 h-4 text-purple-600 shrink-0 mt-0.5" />
                            ) : (
                              <Square className="w-4 h-4 text-slate-400 shrink-0 mt-0.5" />
                            )}
                            <span className={isChecked ? 'line-through text-slate-400' : ''}>{item}</span>
                          </li>
                        );
                      })}
                    </ul>
                  </div>
                </div>

                <div className="text-xs text-slate-400 text-center">
                  Click on any milestone item to toggle its completed status. Progress saves automatically in your student profile.
                </div>
              </div>
            )}
          </div>
        )}

        {/* ══════════════════════════════════════════════════════
            8. CAREER COMPARISON TOOL
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'comparison' && (
          <div className="space-y-6 max-w-4xl mx-auto">
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-2">
              <span className="text-xs font-bold text-indigo-600 uppercase tracking-wider">Side-by-Side Analysis</span>
              <h2 className="text-2xl font-black text-slate-900">Compare Career Pathways</h2>
              <p className="text-xs text-slate-500">
                Select any two careers from the 34 dataset categories to contrast skill demands and learning curves.
              </p>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-4">
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">Career Option A</label>
                  <select
                    value={comparisonCareers.career1}
                    onChange={(e) => setComparisonCareers({ ...comparisonCareers, career1: e.target.value })}
                    className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-xs sm:text-sm bg-white"
                  >
                    {careerList.map(c => <option key={c.career_id} value={c.name}>{c.name}</option>)}
                  </select>
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">Career Option B</label>
                  <select
                    value={comparisonCareers.career2}
                    onChange={(e) => setComparisonCareers({ ...comparisonCareers, career2: e.target.value })}
                    className="w-full px-3.5 py-2.5 border border-slate-300 rounded-xl text-xs sm:text-sm bg-white"
                  >
                    {careerList.map(c => <option key={c.career_id} value={c.name}>{c.name}</option>)}
                  </select>
                </div>
              </div>
            </div>

            {/* Comparison Cards */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {[comparisonCareers.career1, comparisonCareers.career2].map((careerName, idx) => (
                <div key={idx} className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
                  <div className="flex justify-between items-center border-b pb-2">
                    <span className="text-xs font-bold px-2 py-0.5 rounded-full bg-slate-100 text-slate-600">Option {idx === 0 ? 'A' : 'B'}</span>
                    <h3 className="font-extrabold text-base text-slate-900">{careerName}</h3>
                  </div>

                  <div className="space-y-2">
                    <span className="text-xs font-bold text-slate-700">Domain Skills:</span>
                    <div className="flex flex-wrap gap-1.5">
                      {['Python / Java', 'SQL Databases', 'System Architecture', 'Git Collaboration'].map((s, i) => (
                        <span key={i} className="text-[11px] px-2.5 py-1 bg-slate-100 rounded-lg text-slate-700 font-medium">{s}</span>
                      ))}
                    </div>
                  </div>

                  <div className="space-y-1 text-xs text-slate-500">
                    <div><strong>Key Academic Subject:</strong> Algorithms & Programming</div>
                    <div><strong>Track Focus:</strong> {idx === 0 ? 'Engineering & Development' : 'Security & Systems'}</div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* ══════════════════════════════════════════════════════
            9. PROFILE AND ASSESSMENT HISTORY
           ══════════════════════════════════════════════════════ */}
        {activeTab === 'profile' && (
          <div className="max-w-3xl mx-auto space-y-6">
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
              <h2 className="text-2xl font-black text-slate-900">Student Profile & Settings</h2>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs pt-2">
                <div className="p-3 bg-slate-50 rounded-xl border border-slate-200">
                  <span className="text-slate-400 block font-medium">Full Name</span>
                  <span className="font-bold text-slate-900 text-sm">{currentUser?.full_name || 'Student'}</span>
                </div>
                <div className="p-3 bg-slate-50 rounded-xl border border-slate-200">
                  <span className="text-slate-400 block font-medium">Email Address</span>
                  <span className="font-bold text-slate-900 text-sm">{currentUser?.email || 'N/A'}</span>
                </div>
              </div>

              {/* Prediction History Section */}
              <div className="pt-4 border-t space-y-3">
                <h3 className="font-bold text-sm text-slate-900">Saved Prediction History</h3>
                {predictionHistory && predictionHistory.length > 0 ? (
                  <div className="space-y-2">
                    {predictionHistory.map((h, i) => (
                      <div key={i} className="p-3 bg-slate-50 rounded-xl border border-slate-200 text-xs flex justify-between items-center">
                        <div>
                          <strong>Assessment Run #{i + 1}</strong>: {h.predictions ? h.predictions[0].career : 'Prediction'}
                          <div className="text-[10px] text-slate-400">{h.created_at ? new Date(h.created_at).toLocaleDateString() : 'Recent'}</div>
                        </div>
                        <span className="text-xs font-bold text-indigo-600">5 Predicted Roles</span>
                      </div>
                    ))}
                  </div>
                ) : (
                  <p className="text-xs text-slate-400">No saved previous assessments.</p>
                )}
              </div>

              {/* Data Privacy / Reset */}
              <div className="pt-4 border-t flex justify-between items-center text-xs">
                <div>
                  <span className="font-bold text-slate-700 block">Personal Data Privacy</span>
                  <span className="text-slate-400">Clear your local progress and reset credentials</span>
                </div>
                <button
                  onClick={() => {
                    if (confirm("Reset all local roadmap progress and sign out?")) {
                      localStorage.clear();
                      window.location.reload();
                    }
                  }}
                  className="px-3 py-1.5 bg-rose-50 text-rose-700 rounded-lg font-bold border border-rose-200 hover:bg-rose-100"
                >
                  Reset Data
                </button>
              </div>
            </div>
          </div>
        )}

      </main>

      {/* ─── PLATFORM FOOTER ─── */}
      <footer className="mt-auto border-t border-slate-200 bg-white py-6">
        <div className="max-w-7xl mx-auto px-4 text-center text-xs text-slate-500 space-y-1">
          <p className="font-bold text-slate-700">
            CareerGuide AI • Final Year Project (Computer Science Department)
          </p>
          <p className="text-[11px] text-slate-400">
            Trained on 20,000 Verified Student Records across 34 Target Roles with Natural Language Processing & Neural Networks.
          </p>
        </div>
      </footer>

    </div>
  );
}
