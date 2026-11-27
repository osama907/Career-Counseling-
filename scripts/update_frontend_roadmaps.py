import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_JSX_PATH = os.path.join(BASE_DIR, 'frontend', 'src', 'App.jsx')

NEW_JSX_BLOCK = '''        {activeTab === 'domains' && (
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
'''

with open(APP_JSX_PATH, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "        {activeTab === 'domains' && (\n"
end_marker = "        {/* ══════════════════════════════════════════════════════\n            8. CAREER EXPLORER (34 CATEGORIES)"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print(f"Error finding markers! start_idx={start_idx}, end_idx={end_idx}")
    exit(1)

new_content = content[:start_idx] + NEW_JSX_BLOCK + '\n        ' + content[end_idx:]

with open(APP_JSX_PATH, 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Successfully updated App.jsx! New total length: {len(new_content)}")
