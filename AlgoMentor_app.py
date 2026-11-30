
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Aplikasi Saya",
    layout="wide"
)

st.title("Aplikasi Saya")

with open("index.html", "r", encoding="utf-8") as file:
    html_code = file.read()

components.html(
    html_code,
    height=900,
    scrolling=True
)
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AlgoMentor — Asisten Guru & Pemandu Murid</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Google Fonts: Inter & JetBrains Mono -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                        mono: ['JetBrains Mono', 'monospace'],
                    },
                    colors: {
                        brand: {
                            50: '#eef2ff',
                            100: '#e0e7ff',
                            500: '#6366f1',
                            600: '#4f46e5',
                            700: '#4338ca',
                            900: '#312e81',
                        }
                    }
                }
            }
        }
    </script>
    <style>
        body {
            background-color: #f8fafc;
            color: #0f172a;
        }
        .code-editor {
            font-family: 'JetBrains Mono', monospace;
            tab-size: 4;
        }
        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #f1f5f9;
        }
        ::-webkit-scrollbar-thumb {
            background: #cbd5e1;
            border-radius: 9999px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #94a3b8;
        }
        @keyframes pulse-soft {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.6; }
        }
        .animate-pulse-soft {
            animation: pulse-soft 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
        }
    </style>
</head>
<body class="min-h-screen flex flex-col antialiased selection:bg-brand-100 selection:text-brand-900">

    <!-- Toast Notification Container -->
    <div id="toast-container" class="fixed bottom-5 right-5 z-50 flex flex-col gap-2 pointer-events-none"></div>

    <!-- Header / Navigation -->
    <header class="bg-white border-b border-slate-200 sticky top-0 z-40 shadow-sm">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between gap-4">
            <!-- Brand -->
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-brand-600 to-violet-600 flex items-center justify-center text-white shadow-md shadow-brand-500/20">
                    <i data-lucide="cpu" class="w-5 h-5"></i>
                </div>
                <div>
                    <h1 class="font-bold text-lg tracking-tight text-slate-900 flex items-center gap-2">
                        AlgoMentor
                        <span class="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-brand-50 text-brand-700 border border-brand-200">AI Python Lab</span>
                    </h1>
                    <p class="text-xs text-slate-500 hidden sm:block">Asisten Penyusun Soal & Pemandu Berpikir Komputasional</p>
                </div>
            </div>

            <!-- Navigation Tabs -->
            <nav class="flex flex-wrap bg-slate-100 p-1 rounded-xl border border-slate-200/80 gap-1" aria-label="Tabs">
                <button onclick="switchTab('guru-soal')" id="tab-guru-soal" class="nav-btn active flex items-center gap-1.5 px-2.5 sm:px-3.5 py-2 rounded-lg text-xs font-medium transition-all bg-white text-brand-700 shadow-sm">
                    <i data-lucide="book-open-check" class="w-4 h-4"></i>
                    <span>1. Generator Soal (TP.1–3)</span>
                </button>
                <button onclick="switchTab('detektif-bug')" id="tab-detektif-bug" class="nav-btn flex items-center gap-1.5 px-2.5 sm:px-3.5 py-2 rounded-lg text-xs font-medium transition-all text-slate-600 hover:text-slate-900">
                    <i data-lucide="bug" class="w-4 h-4"></i>
                    <span>2. Detektif Bug (TP.4)</span>
                </button>
                <button onclick="switchTab('murid-lab')" id="tab-murid-lab" class="nav-btn flex items-center gap-1.5 px-2.5 sm:px-3.5 py-2 rounded-lg text-xs font-medium transition-all text-slate-600 hover:text-slate-900">
                    <i data-lucide="compass" class="w-4 h-4"></i>
                    <span>3. Petunjuk Bertahap</span>
                </button>
                <button onclick="switchTab('guru-analitik')" id="tab-guru-analitik" class="nav-btn flex items-center gap-1.5 px-2.5 sm:px-3.5 py-2 rounded-lg text-xs font-medium transition-all text-slate-600 hover:text-slate-900 relative">
                    <i data-lucide="bar-chart-3" class="w-4 h-4"></i>
                    <span>4. Rekap Miskonsepsi</span>
                    <span id="badge-miskonsepsi" class="ml-0.5 px-1.5 py-0.2 text-[10px] font-bold rounded-full bg-amber-100 text-amber-800 border border-amber-200">4</span>
                </button>
                <button onclick="switchTab('pustaka-materi')" id="tab-pustaka-materi" class="nav-btn flex items-center gap-1.5 px-2.5 sm:px-3.5 py-2 rounded-lg text-xs font-medium transition-all text-slate-600 hover:text-slate-900">
                    <i data-lucide="library" class="w-4 h-4"></i>
                    <span>5. Pustaka & TP</span>
                </button>
            </nav>
        </div>
    </header>

    <!-- Main Content Area -->
    <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6">

        <!-- ===================================================================== -->
        <!-- FITUR 1: GENERATOR LATIHAN BERJENJANG (MODE GURU - TP.1 s.d. TP.3)    -->
        <!-- ===================================================================== -->
        <section id="view-guru-soal" class="tab-view space-y-6">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
                
                <!-- Control Panel (Left) -->
                <div class="lg:col-span-4 bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-5">
                    <div class="border-b border-slate-100 pb-4">
                        <span class="text-xs font-semibold uppercase tracking-wider text-brand-600">Mode Penyusun Kurikulum</span>
                        <h2 class="text-lg font-bold text-slate-900 mt-1">Rancang Set Soal Berjenjang</h2>
                        <p class="text-xs text-slate-500 mt-1">Pilih parameter pembelajaran, AI akan menyusun 3 tingkat kesulitan (Dasar, Menengah, Tantangan) lengkap dengan kunci & rubrik yang dapat Anda sunting.</p>
                    </div>

                    <div class="space-y-4">
                        <!-- Pemetaan Tujuan Pembelajaran (TP.1 - TP.3) -->
                        <div>
                            <label for="input-tp" class="block text-xs font-semibold text-slate-700 mb-1.5">Fokus Tujuan Pembelajaran (TP)</label>
                            <select id="input-tp" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-800 focus:border-brand-500 focus:bg-white focus:outline-none focus:ring-2 focus:ring-brand-500/20 transition">
                                <option value="TP.1–TP.3 Terpadu (Algoritma, Python Dasar & List)">TP.1–TP.3 Terpadu (Algoritma, Python & List)</option>
                                <option value="TP.1: Menyusun Algoritma (Pseudocode & Diagram Alir)">TP.1: Algoritma (Pseudocode & Diagram Alir)</option>
                                <option value="TP.2: Translasi ke Program Python Terstruktur (if-elif-else, loop)">TP.2: Program Python Terstruktur (if-elif-else, loop)</option>
                                <option value="TP.3: Pengolahan Sekumpulan Data dengan List (jumlah, rata-rata, max)">TP.3: Pengolahan Data List (jumlah, rata-rata, max)</option>
                            </select>
                        </div>

                        <!-- Topik -->
                        <div>
                            <label for="input-topik" class="block text-xs font-semibold text-slate-700 mb-1.5">Topik Algoritma / Python</label>
                            <select id="input-topik" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-800 focus:border-brand-500 focus:bg-white focus:outline-none focus:ring-2 focus:ring-brand-500/20 transition">
                                <option value="Sekuensial & Pseudocode Dasar">Sekuensial & Pseudocode Dasar (TP.1)</option>
                                <option value="Percabangan (if-elif-else)" selected>Percabangan (if-elif-else) (TP.2)</option>
                                <option value="Perulangan (for & while loop)">Perulangan (for & while loop) (TP.2)</option>
                                <option value="Pengolahan Data List (Jumlah, Rata-rata, Maksimum)">Pengolahan Data List (Jumlah, Rata-rata, Max) (TP.3)</option>
                            </select>
                        </div>

                        <!-- Tingkat -->
                        <div>
                            <label for="input-tingkat" class="block text-xs font-semibold text-slate-700 mb-1.5">Tingkat Peserta Didik</label>
                            <select id="input-tingkat" class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-800 focus:border-brand-500 focus:bg-white focus:outline-none focus:ring-2 focus:ring-brand-500/20 transition">
                                <option value="Pemula (SMP / Fase D)">Pemula (SMP / Fase D)</option>
                                <option value="Menengah (SMA / Fase E-F)" selected>Menengah (SMA / Fase E-F)</option>
                                <option value="Lanjut (Persiapan Olimpiade / Mahasiswa)">Lanjut (Olimpiade / Mahasiswa)</option>
                            </select>
                        </div>

                        <!-- Konteks -->
                        <div>
                            <label for="input-konteks" class="block text-xs font-semibold text-slate-700 mb-1.5">Konteks Dunia Nyata</label>
                            <input type="text" id="input-konteks" value="Kantin Sekolah & Kasir Digital" placeholder="Misal: Transportasi Online, Skor Game, Cuaca..." class="w-full rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2.5 text-sm text-slate-800 focus:border-brand-500 focus:bg-white focus:outline-none focus:ring-2 focus:ring-brand-500/20 transition">
                            <div class="flex flex-wrap gap-1.5 mt-2">
                                <button type="button" onclick="setKonteks('Kantin Sekolah & Kasir Digital')" class="text-[11px] px-2 py-1 rounded-md bg-slate-100 hover:bg-slate-200 text-slate-600 transition">Kantin Sekolah</button>
                                <button type="button" onclick="setKonteks('Sistem Poin & Nyawa Game RPG')" class="text-[11px] px-2 py-1 rounded-md bg-slate-100 hover:bg-slate-200 text-slate-600 transition">Game RPG</button>
                                <button type="button" onclick="setKonteks('Pemantauan Suhu & Cuaca BMKG')" class="text-[11px] px-2 py-1 rounded-md bg-slate-100 hover:bg-slate-200 text-slate-600 transition">Cuaca BMKG</button>
                            </div>
                        </div>

                        <!-- Generate Button -->
                        <button id="btn-generate-soal" onclick="generateSoalSet()" class="w-full py-3 px-4 rounded-xl bg-brand-600 hover:bg-brand-700 active:scale-[0.99] text-white font-semibold text-sm shadow-md shadow-brand-600/20 flex items-center justify-center gap-2 transition">
                            <i data-lucide="sparkles" class="w-4 h-4"></i>
                            <span>Susun Set Soal dengan AI</span>
                        </button>
                    </div>

                    <!-- Info Box -->
                    <div class="rounded-xl bg-amber-50/80 border border-amber-200/80 p-3.5 text-xs text-amber-900 space-y-1">
                        <div class="font-semibold flex items-center gap-1.5">
                            <i data-lucide="edit-3" class="w-3.5 h-3.5 text-amber-600"></i>
                            <span>Kendali Penuh di Tangan Guru</span>
                        </div>
                        <p class="text-amber-800/90 leading-relaxed">Setiap soal dipetakan ke indikator <strong>TP.1–TP.3</strong>. Klik langsung pada teks soal, kunci jawaban, atau rubrik penilaian di panel kanan untuk menyunting sebelum diterbitkan ke murid.</p>
                    </div>
                </div>

                <!-- Generated Questions & Editable Area (Right) -->
                <div class="lg:col-span-8 space-y-4">
                    <div class="flex flex-wrap items-center justify-between gap-3 bg-white px-5 py-3.5 rounded-2xl border border-slate-200 shadow-sm">
                        <div>
                            <h3 id="soal-header-title" class="font-bold text-slate-800 text-sm sm:text-base">Set Soal: Percabangan (if-elif-else) — Kantin Sekolah</h3>
                            <p class="text-xs text-slate-500">Semua kolom di bawah ini dapat disunting langsung (klik teks untuk mengedit).</p>
                        </div>
                        <div class="flex items-center gap-2">
                            <button onclick="saveEditedSoal()" class="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold flex items-center gap-1.5 shadow-sm transition">
                                <i data-lucide="check-circle-2" class="w-4 h-4"></i>
                                <span>Simpan & Terbitkan ke Lab Murid</span>
                            </button>
                        </div>
                    </div>

                    <!-- Loading Skeleton -->
                    <div id="soal-loading" class="hidden bg-white rounded-2xl border border-slate-200 p-8 text-center space-y-3">
                        <div class="w-10 h-10 border-4 border-brand-200 border-t-brand-600 rounded-full animate-spin mx-auto"></div>
                        <p class="text-sm font-semibold text-slate-700">AI sedang merancang soal berjenjang, kunci jawaban, dan rubrik...</p>
                        <p class="text-xs text-slate-500">Menyesuaikan konteks dan tingkat kesulitan pedagogis.</p>
                    </div>

                    <!-- Cards Container -->
                    <div id="soal-cards-container" class="space-y-4">
                        <!-- Rendered via JS -->
                    </div>
                </div>
            </div>
        </section>

        <!-- ===================================================================== -->
        <!-- FITUR 2: DETEKTIF BUG (LATIHAN DEBUGGING & TRACING ALUR - TP.4)       -->
        <!-- ===================================================================== -->
        <section id="view-detektif-bug" class="tab-view hidden space-y-6">
            <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm flex flex-wrap items-center justify-between gap-4">
                <div>
                    <div class="flex items-center gap-2">
                        <span class="px-2.5 py-0.5 rounded-full bg-rose-50 text-rose-700 border border-rose-200 text-xs font-bold">TP.4: Debugging & Penelusuran Alur</span>
                        <span class="text-xs text-slate-500">Membangun Kemandirian Belajar</span>
                    </div>
                    <h2 class="text-lg font-bold text-slate-900 mt-1">Detektif Bug: Bedah Kasus Kode Bermasalah</h2>
                    <p class="text-xs sm:text-sm text-slate-500">Pilih kasus program bermasalah, baca pesan error Python, telusuri nilai variabel langkah demi langkah, lalu perbaiki hingga lulus uji!</p>
                </div>
                <div class="flex flex-wrap items-center gap-2">
                    <select id="bug-case-selector" onchange="loadBugCase()" class="rounded-xl border border-slate-300 bg-slate-50 px-3.5 py-2 text-xs sm:text-sm font-medium text-slate-800 focus:border-brand-500 focus:outline-none">
                        <option value="0">Kasus #1: Kasir Kantin (TypeError & SyntaxError — TP.2/TP.4)</option>
                        <option value="1">Kasus #2: Rata-rata & Nilai Tertinggi List (Logic Bug — TP.3/TP.4)</option>
                        <option value="2">Kasus #3: Perulangan Hitung Mundur (Infinite Loop — TP.2/TP.4)</option>
                    </select>
                </div>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
                <!-- Left: Skenario Kasus, Pesan Error & Editor Perbaikan -->
                <div class="lg:col-span-7 space-y-4">
                    <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-3">
                        <div class="flex items-center justify-between">
                            <h3 id="bug-title" class="font-bold text-slate-900 text-sm sm:text-base">Kasus #1: Kasir Kantin Gagal Menghitung Diskon</h3>
                            <span id="bug-tp-badge" class="text-[11px] font-semibold px-2.5 py-0.5 rounded-md bg-indigo-50 text-indigo-700 border border-indigo-200">TP.2 & TP.4</span>
                        </div>
                        <p id="bug-story" class="text-xs sm:text-sm text-slate-600 leading-relaxed"></p>
                        
                        <!-- Terminal Traceback Output -->
                        <div class="rounded-xl bg-rose-950 text-rose-200 p-3.5 font-mono text-xs space-y-1 border border-rose-800">
                            <div class="text-[10px] uppercase tracking-wider text-rose-400 font-semibold flex items-center gap-1.5">
                                <i data-lucide="alert-triangle" class="w-3.5 h-3.5"></i> Pesan Kesalahan Konsol Python (Traceback):
                            </div>
                            <pre id="bug-traceback" class="whitespace-pre-wrap leading-relaxed"></pre>
                        </div>
                    </div>

                    <!-- Editor Perbaikan Murid -->
                    <div class="bg-slate-900 rounded-2xl border border-slate-800 shadow-lg overflow-hidden">
                        <div class="flex items-center justify-between px-4 py-2.5 bg-slate-800/90 border-b border-slate-700">
                            <span class="text-xs font-mono text-slate-300 flex items-center gap-2">
                                <i data-lucide="wrench" class="w-3.5 h-3.5 text-amber-400"></i> investigasi_bug.py
                            </span>
                            <button onclick="resetBugCaseCode()" class="text-[11px] px-2.5 py-1 rounded-md bg-slate-700 hover:bg-slate-600 text-slate-200 transition">
                                Reset Kode Awal
                            </button>
                        </div>
                        <div class="p-4">
                            <textarea id="bug-editor" rows="9" spellcheck="false" class="w-full bg-transparent text-emerald-300 code-editor text-sm leading-relaxed focus:outline-none resize-y"></textarea>
                        </div>
                        <div class="px-4 py-3 bg-slate-800/60 border-t border-slate-800 flex flex-wrap items-center justify-between gap-2">
                            <button onclick="sendBugCodeToScaffolding()" class="px-3.5 py-2 rounded-xl bg-slate-700 hover:bg-slate-600 text-slate-100 text-xs font-semibold flex items-center gap-1.5 transition">
                                <i data-lucide="compass" class="w-3.5 h-3.5 text-violet-400"></i>
                                <span>Bawa ke Pemandu Bertahap</span>
                            </button>
                            <button id="btn-verify-bug" onclick="verifyBugFix()" class="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs sm:text-sm font-semibold flex items-center gap-1.5 shadow-md shadow-emerald-600/20 transition">
                                <i data-lucide="check-circle" class="w-4 h-4"></i>
                                <span>Uji & Verifikasi Perbaikan</span>
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Right: Penelusuran Alur Eksekusi (Dry-Run Tracing) & Hasil Uji -->
                <div class="lg:col-span-5 space-y-4">
                    <!-- Dry-Run Execution Table -->
                    <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-3">
                        <div class="flex items-center justify-between border-b border-slate-100 pb-2.5">
                            <div>
                                <span class="text-[11px] font-semibold uppercase tracking-wider text-brand-600">Alat Bantu TP.4</span>
                                <h3 class="text-sm font-bold text-slate-900">Tabel Penelusuran Alur Eksekusi (Dry-Run)</h3>
                            </div>
                            <i data-lucide="git-commit-horizontal" class="w-4 h-4 text-slate-400"></i>
                        </div>
                        <p class="text-xs text-slate-500">Amati bagaimana Python mengeksekusi baris demi baris sebelum bug diperbaiki:</p>
                        <div class="overflow-x-auto rounded-xl border border-slate-200">
                            <table class="w-full text-left text-xs">
                                <thead class="bg-slate-50 text-slate-600 font-semibold border-b border-slate-200">
                                    <tr>
                                        <th class="py-2 px-3">Baris</th>
                                        <th class="py-2 px-3">Keadaan Variabel</th>
                                        <th class="py-2 px-3">Status Alur</th>
                                    </tr>
                                </thead>
                                <tbody id="bug-trace-tbody" class="divide-y divide-slate-100">
                                    <!-- Populated by JS -->
                                </tbody>
                            </table>
                        </div>
                    </div>

                    <!-- Verification Result Box -->
                    <div id="bug-result-box" class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-2.5">
                        <h4 class="text-xs font-bold uppercase tracking-wider text-slate-500">Hasil Pengujian Program</h4>
                        <div id="bug-result-content" class="text-xs sm:text-sm text-slate-600 bg-slate-50 p-3.5 rounded-xl border border-slate-200/80 leading-relaxed">
                            Perbaiki kode di editor kiri lalu klik <strong>"Uji & Verifikasi Perbaikan"</strong> untuk memeriksa apakah alur logika dan output sudah bebas bug.
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- ===================================================================== -->
        <!-- FITUR 3: PEMANDU PETUNJUK BERTAHAP (MURID - SCAFFOLDING TANPA BOCORAN)-->
        <!-- ===================================================================== -->
        <section id="view-murid-lab" class="tab-view hidden space-y-6">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
                
                <!-- Left Column: Problem Statement & Code Editor -->
                <div class="lg:col-span-7 space-y-4">
                    <!-- Active Problem Selector -->
                    <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-3">
                        <div class="flex flex-wrap items-center justify-between gap-2">
                            <span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-brand-50 text-brand-700 text-xs font-semibold border border-brand-200">
                                <i data-lucide="target" class="w-3.5 h-3.5"></i> Tantangan Aktif
                            </span>
                            <select id="murid-soal-selector" onchange="selectMuridSoal()" class="text-xs font-medium rounded-lg border border-slate-300 bg-slate-50 px-3 py-1.5 text-slate-700 focus:outline-none focus:border-brand-500">
                                <!-- Populated from soalSet -->
                            </select>
                        </div>
                        <h2 id="murid-soal-judul" class="text-base font-bold text-slate-900">Level 1 (Dasar): Diskon Jajan Kantin</h2>
                        <p id="murid-soal-deskripsi" class="text-sm text-slate-600 leading-relaxed bg-slate-50 p-3.5 rounded-xl border border-slate-200/70">
                            Buatlah program Python yang menerima input total belanja (`total`). Jika total belanja lebih dari atau sama dengan 50000, berikan diskon 10% dan cetak harga akhir. Jika kurang, cetak total belanja tanpa diskon.
                        </p>
                    </div>

                    <!-- Python Code Editor -->
                    <div class="bg-slate-900 rounded-2xl border border-slate-800 shadow-lg overflow-hidden">
                        <div class="flex items-center justify-between px-4 py-2.5 bg-slate-800/90 border-b border-slate-700">
                            <div class="flex items-center gap-2">
                                <span class="w-3 h-3 rounded-full bg-rose-500"></span>
                                <span class="w-3 h-3 rounded-full bg-amber-400"></span>
                                <span class="w-3 h-3 rounded-full bg-emerald-500"></span>
                                <span class="ml-2 text-xs font-mono text-slate-300">solusi_murid.py</span>
                            </div>
                            <div class="flex items-center gap-2">
                                <button onclick="loadSampleBuggyCode()" class="text-[11px] px-2.5 py-1 rounded-md bg-slate-700 hover:bg-slate-600 text-slate-200 transition">
                                    Muat Contoh Kode Bermasalah
                                </button>
                            </div>
                        </div>

                        <div class="p-4">
                            <label for="murid-nama" class="sr-only">Nama Murid</label>
                            <div class="flex items-center gap-2 mb-3 pb-2 border-b border-slate-800">
                                <span class="text-xs text-slate-400">Nama Murid:</span>
                                <input type="text" id="murid-nama" value="Raka Pratama" class="bg-slate-800 text-slate-200 text-xs px-2.5 py-1 rounded border border-slate-700 focus:outline-none focus:border-brand-500 w-44">
                            </div>
                            <textarea id="murid-code" rows="11" spellcheck="false" placeholder="# Tempelkan atau tulis kode Python kamu di sini..." class="w-full bg-transparent text-emerald-300 code-editor text-sm leading-relaxed focus:outline-none resize-y">total = input("Masukkan total belanja: ")
if total > 50000
    diskon = total * 10
    bayar = total - diskon
    print("Total bayar:", bayar)
else:
    print("Total bayar:", total)</textarea>
                        </div>

                        <div class="px-4 py-3 bg-slate-800/60 border-t border-slate-800 flex flex-wrap items-center justify-between gap-3">
                            <p class="text-[11px] text-slate-400 flex items-center gap-1.5">
                                <i data-lucide="shield-check" class="w-3.5 h-3.5 text-emerald-400"></i>
                                <span>Mode Anti-Contek: AI hanya memberi petunjuk bertahap, bukan kode jawaban utuh.</span>
                            </p>
                            <button id="btn-analisis-kode" onclick="analyzeStudentCode()" class="px-4 py-2.5 rounded-xl bg-brand-600 hover:bg-brand-500 active:scale-[0.99] text-white text-xs sm:text-sm font-semibold flex items-center gap-2 shadow-md shadow-brand-600/30 transition">
                                <i data-lucide="compass" class="w-4 h-4"></i>
                                <span>Minta Petunjuk Bertahap</span>
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Right Column: Step-by-Step Scaffolding Guidance -->
                <div class="lg:col-span-5 space-y-4">
                    <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-4">
                        <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                            <div>
                                <span class="text-xs font-semibold uppercase tracking-wider text-violet-600">Pemandu Sokratik AI</span>
                                <h3 class="text-base font-bold text-slate-900">Bantuan Bertahap (3 Lapis)</h3>
                            </div>
                            <span id="hint-progress-badge" class="text-xs font-semibold px-2.5 py-1 rounded-full bg-slate-100 text-slate-600">Siap Menganalisis</span>
                        </div>

                        <!-- Loading State -->
                        <div id="hint-loading" class="hidden py-10 text-center space-y-3">
                            <div class="w-9 h-9 border-4 border-violet-200 border-t-violet-600 rounded-full animate-spin mx-auto"></div>
                            <p class="text-sm font-medium text-slate-700">Memeriksa alur logika & sintaks kodemu...</p>
                            <p class="text-xs text-slate-500">Menyiapkan petunjuk bertahap tanpa membocorkan jawaban.</p>
                        </div>

                        <!-- Empty State -->
                        <div id="hint-empty" class="py-8 text-center space-y-3">
                            <div class="w-12 h-12 rounded-2xl bg-violet-50 text-violet-600 flex items-center justify-center mx-auto">
                                <i data-lucide="lightbulb" class="w-6 h-6"></i>
                            </div>
                            <div class="space-y-1 max-w-xs mx-auto">
                                <p class="text-sm font-semibold text-slate-800">Butuh bantuan memecahkan bug?</p>
                                <p class="text-xs text-slate-500 leading-relaxed">Tempelkan kode Python-mu di editor kiri lalu klik <strong>"Minta Petunjuk Bertahap"</strong>. Petunjuk akan dibuka satu per satu agar kamu tetap berlatih berpikir mandiri.</p>
                            </div>
                        </div>

                        <!-- 3-Tier Progressive Hints Container -->
                        <div id="hint-steps-container" class="hidden space-y-3">
                            
                            <!-- Step 1: Arah Berpikir -->
                            <div class="rounded-xl border border-sky-200 bg-sky-50/60 p-4 space-y-2 transition-all">
                                <div class="flex items-center justify-between">
                                    <span class="text-xs font-bold text-sky-800 flex items-center gap-1.5">
                                        <span class="w-5 h-5 rounded-full bg-sky-600 text-white text-[11px] flex items-center justify-center">1</span>
                                        Tahap 1: Arah Berpikir & Konsep
                                    </span>
                                    <span class="text-[10px] font-semibold uppercase px-2 py-0.5 rounded bg-sky-100 text-sky-700">Terbuka</span>
                                </div>
                                <p id="hint-step-1" class="text-xs sm:text-sm text-slate-700 leading-relaxed"></p>
                            </div>

                            <!-- Step 2: Lokasi Bagian Bermasalah -->
                            <div id="card-step-2" class="rounded-xl border border-amber-200 bg-amber-50/50 p-4 space-y-2 transition-all">
                                <div class="flex items-center justify-between">
                                    <span class="text-xs font-bold text-amber-800 flex items-center gap-1.5">
                                        <span class="w-5 h-5 rounded-full bg-amber-500 text-white text-[11px] flex items-center justify-center">2</span>
                                        Tahap 2: Lokasi Bagian Bermasalah
                                    </span>
                                    <button id="btn-unlock-2" onclick="unlockHint(2)" class="text-xs font-semibold px-2.5 py-1 rounded-lg bg-amber-500 hover:bg-amber-600 text-white transition flex items-center gap-1">
                                        <i data-lucide="lock-open" class="w-3 h-3"></i> Buka Petunjuk 2
                                    </button>
                                </div>
                                <div id="hint-step-2-locked" class="text-xs text-amber-800/80 italic">
                                    Coba periksa kodemu berdasarkan petunjuk pertama dulu. Jika masih buntu, buka lokasi spesifik masalahnya di sini.
                                </div>
                                <p id="hint-step-2" class="hidden text-xs sm:text-sm text-slate-700 leading-relaxed"></p>
                            </div>

                            <!-- Step 3: Contoh Serupa (Analogi) -->
                            <div id="card-step-3" class="rounded-xl border border-violet-200 bg-violet-50/50 p-4 space-y-2 transition-all">
                                <div class="flex items-center justify-between">
                                    <span class="text-xs font-bold text-violet-800 flex items-center gap-1.5">
                                        <span class="w-5 h-5 rounded-full bg-violet-600 text-white text-[11px] flex items-center justify-center">3</span>
                                        Tahap 3: Contoh Kasus Serupa (Analogi)
                                    </span>
                                    <button id="btn-unlock-3" onclick="unlockHint(3)" class="text-xs font-semibold px-2.5 py-1 rounded-lg bg-violet-600 hover:bg-violet-700 text-white transition flex items-center gap-1">
                                        <i data-lucide="lock-open" class="w-3 h-3"></i> Buka Contoh Serupa
                                    </button>
                                </div>
                                <div id="hint-step-3-locked" class="text-xs text-violet-800/80 italic">
                                    Menampilkan contoh mini pada konteks berbeda agar kamu bisa menerapkan polanya sendiri tanpa menyalin jawaban.
                                </div>
                                <div id="hint-step-3" class="hidden space-y-2">
                                    <p id="hint-step-3-text" class="text-xs sm:text-sm text-slate-700 leading-relaxed"></p>
                                    <pre id="hint-step-3-code" class="bg-slate-900 text-emerald-300 p-3 rounded-lg text-xs font-mono overflow-x-auto"></pre>
                                </div>
                            </div>

                            <!-- Recorded Misconception Notice -->
                            <div class="pt-2 border-t border-slate-100 flex items-center justify-between text-[11px] text-slate-500">
                                <span>Pola kesalahan terdeteksi & dicatat untuk evaluasi guru:</span>
                                <span id="detected-misconception-tag" class="font-semibold text-rose-700 bg-rose-50 px-2 py-0.5 rounded border border-rose-200">-</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- ===================================================================== -->
        <!-- FITUR 4: REKAP MISKONSEPSI KELAS & INDIKATOR KETERCAPAIAN TP (GURU)   -->
        <!-- ===================================================================== -->
        <section id="view-guru-analitik" class="tab-view hidden space-y-6">
            
            <!-- Top Summary Banner & AI Synthesis -->
            <div class="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm space-y-5">
                <div class="flex flex-wrap items-start justify-between gap-4">
                    <div>
                        <span class="text-xs font-semibold uppercase tracking-wider text-brand-600">Diagnostik Pembelajaran & Evaluasi TP.1–TP.4</span>
                        <h2 class="text-xl font-bold text-slate-900 mt-1">Rekap Miskonsepsi Kelas, Indikator Ketercapaian & Tindak Lanjut</h2>
                        <p class="text-xs sm:text-sm text-slate-500 mt-1">Setiap kesalahan murid dikelompokkan berdasarkan jenis miskonsepsi dan dipetakan ke TP.1–TP.4 untuk menentukan kelompok <strong>Remedial</strong> maupun <strong>Pengayaan</strong>.</p>
                    </div>
                    <button id="btn-ringkas-kelas" onclick="generateClassSummary()" class="px-4 py-2.5 rounded-xl bg-brand-600 hover:bg-brand-700 text-white text-xs sm:text-sm font-semibold flex items-center gap-2 shadow-md shadow-brand-600/20 transition">
                        <i data-lucide="sparkles" class="w-4 h-4"></i>
                        <span>Perbarui Rangkuman & Rencana Remedial/Pengayaan</span>
                    </button>
                </div>

                <!-- Indikator Ketercapaian TP.1 - TP.4 Bar -->
                <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                    <div class="rounded-xl border border-slate-200 bg-slate-50/70 p-3.5 space-y-1.5">
                        <div class="flex items-center justify-between">
                            <span class="text-xs font-bold text-slate-800">TP.1: Algoritma & Alir</span>
                            <span id="tp1-score" class="text-xs font-extrabold text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">85% Tercapai</span>
                        </div>
                        <p class="text-[11px] text-slate-500">Pseudocode & diagram alir sekuensial/percabangan.</p>
                        <span class="inline-block text-[10px] font-semibold text-emerald-700">Status: Siap Pengayaan</span>
                    </div>
                    <div class="rounded-xl border border-amber-200 bg-amber-50/50 p-3.5 space-y-1.5">
                        <div class="flex items-center justify-between">
                            <span class="text-xs font-bold text-slate-800">TP.2: Python Terstruktur</span>
                            <span id="tp2-score" class="text-xs font-extrabold text-amber-800 bg-amber-100 px-2 py-0.5 rounded border border-amber-300">62% Tercapai</span>
                        </div>
                        <p class="text-[11px] text-slate-600">Tipe data input(), operator, if–elif–else, loop.</p>
                        <span class="inline-block text-[10px] font-semibold text-amber-800">Status: Perlu Remedial Terbimbing</span>
                    </div>
                    <div class="rounded-xl border border-slate-200 bg-slate-50/70 p-3.5 space-y-1.5">
                        <div class="flex items-center justify-between">
                            <span class="text-xs font-bold text-slate-800">TP.3: Pengolahan List</span>
                            <span id="tp3-score" class="text-xs font-extrabold text-sky-700 bg-sky-50 px-2 py-0.5 rounded border border-sky-200">74% Tercapai</span>
                        </div>
                        <p class="text-[11px] text-slate-500">Menghitung jumlah, rata-rata, dan nilai terbesar.</p>
                        <span class="inline-block text-[10px] font-semibold text-sky-700">Status: Latihan Mandiri</span>
                    </div>
                    <div class="rounded-xl border border-rose-200 bg-rose-50/40 p-3.5 space-y-1.5">
                        <div class="flex items-center justify-between">
                            <span class="text-xs font-bold text-slate-800">TP.4: Debugging & Trace</span>
                            <span id="tp4-score" class="text-xs font-extrabold text-rose-700 bg-rose-100 px-2 py-0.5 rounded border border-rose-200">58% Tercapai</span>
                        </div>
                        <p class="text-[11px] text-slate-600">Membaca pesan error & menelusuri alur eksekusi.</p>
                        <span class="inline-block text-[10px] font-semibold text-rose-700">Status: Fokus Detektif Bug</span>
                    </div>
                </div>

                <!-- AI Executive Summary & Remedial/Enrichment Card -->
                <div id="class-summary-box" class="rounded-xl bg-gradient-to-r from-brand-50 via-indigo-50/70 to-violet-50 border border-brand-200/80 p-4 sm:p-5 space-y-3">
                    <div class="flex items-center gap-2 text-brand-800 font-bold text-xs sm:text-sm">
                        <i data-lucide="bot" class="w-4 h-4 text-brand-600"></i>
                        <span>Ringkasan Eksekutif & Rekomendasi Remedial / Pengayaan:</span>
                    </div>
                    <p id="class-summary-text" class="text-xs sm:text-sm text-slate-700 leading-relaxed">
                        Mayoritas murid (50%) mengalami miskonsepsi <strong>Tipe Data Input (`str` vs `int`/`float`)</strong> pada indikator <strong>TP.2</strong> dan kurang teliti membaca pesan <code>TypeError</code>/<code>SyntaxError</code> (<strong>TP.4</strong>). <strong>Kelompok Remedial (Alya, Dimas, Bima):</strong> berikan latihan konversi tipe data dan 2 kasus <em>Detektif Bug</em> dasar. <strong>Kelompok Pengayaan (Nadia & murid tuntas TP.1–TP.3):</strong> berikan tantangan pengolahan <code>list</code> nilai ujian dengan validasi data kosong.
                    </p>
                </div>
            </div>

            <!-- Misconception Clusters Grid -->
            <div id="misconception-clusters-grid" class="grid grid-cols-1 md:grid-cols-2 gap-5">
                <!-- Populated dynamically via JS -->
            </div>

            <!-- Detailed Student Log Table -->
            <div class="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
                <div class="px-5 py-4 border-b border-slate-100 flex items-center justify-between">
                    <h3 class="font-bold text-sm text-slate-800">Log Aktivitas & Diagnosis Murid Terbaru</h3>
                    <span class="text-xs text-slate-500">Data terhubung langsung dengan Lab Murid (b)</span>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="bg-slate-50 text-[11px] font-semibold uppercase tracking-wider text-slate-500 border-b border-slate-200">
                                <th class="py-3 px-4">Nama Murid</th>
                                <th class="py-3 px-4">TP Terkait</th>
                                <th class="py-3 px-4">Kategori Miskonsepsi</th>
                                <th class="py-3 px-4">Cuplikan Kode Bermasalah</th>
                                <th class="py-3 px-4">Catatan Diagnosis & Tindak Lanjut</th>
                            </tr>
                        </thead>
                        <tbody id="misconception-log-tbody" class="divide-y divide-slate-100 text-xs">
                            <!-- Populated dynamically -->
                        </tbody>
                    </table>
                </div>
            </div>

        </section>

        <!-- ===================================================================== -->
        <!-- FITUR 5: PUSTAKA MATERI DAN PANDUAN SINGKAT (TP.1 - TP.4)             -->
        <!-- ===================================================================== -->
        <section id="view-pustaka-materi" class="tab-view hidden space-y-6">
            <!-- Header Banner -->
            <div class="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm space-y-3">
                <span class="text-xs font-semibold uppercase tracking-wider text-brand-600">Referensi Belajar Mandiri & Panduan Kurikulum</span>
                <h2 class="text-xl font-bold text-slate-900">Pustaka Materi Python & Panduan Singkat (TP.1–TP.4)</h2>
                <p class="text-xs sm:text-sm text-slate-600 max-w-3xl">Gunakan lembar contekan (<em>cheat sheet</em>) konsep berikut saat menyusun algoritma, menulis kode Python, mengolah data <code>list</code>, maupun saat melacak bug tanpa bergantung pada jawaban instan.</p>
            </div>

            <!-- 4 Cards Mapped Directly to TP.1 - TP.4 -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                
                <!-- TP.1 Card -->
                <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-3">
                    <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                        <span class="px-2.5 py-1 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200 text-xs font-bold">TP.1 — Algoritma & Diagram Alir</span>
                        <i data-lucide="workflow" class="w-4 h-4 text-emerald-600"></i>
                    </div>
                    <h3 class="font-bold text-slate-900 text-sm">Menyusun Pseudocode & Alur Logika</h3>
                    <p class="text-xs text-slate-600 leading-relaxed">Sebelum menulis kode Python, pecah masalah menjadi 3 struktur dasar: <strong>Sekuensial</strong> (berurutan), <strong>Percabangan</strong> (keputusan Ya/Tidak), dan <strong>Perulangan</strong> (aksi berulang).</p>
                    <div class="bg-slate-900 text-slate-200 rounded-xl p-3.5 font-mono text-xs space-y-1">
                        <div class="text-emerald-400 font-semibold"># Contoh Pseudocode Standar:</div>
                        <pre class="text-slate-300 leading-relaxed">MULAI
  INPUT nilai_ujian
  JIKA nilai_ujian >= 75 MAKA
    TAMPILKAN "Tuntas"
  SELAIN ITU
    TAMPILKAN "Remedial"
  AKHIR JIKA
SELESAI</pre>
                    </div>
                    <div class="text-[11px] text-slate-500 bg-slate-50 p-2.5 rounded-lg border border-slate-200/70">
                        <strong>Simbol Diagram Alir:</strong> Oval (Mulai/Selesai), Jajar Genjang (Input/Output), Persegi Panjang (Proses), Belah Ketupat (Keputusan/Cabang).
                    </div>
                </div>

                <!-- TP.2 Card -->
                <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-3">
                    <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                        <span class="px-2.5 py-1 rounded-lg bg-brand-50 text-brand-700 border border-brand-200 text-xs font-bold">TP.2 — Python Terstruktur</span>
                        <i data-lucide="code-2" class="w-4 h-4 text-brand-600"></i>
                    </div>
                    <h3 class="font-bold text-slate-900 text-sm">Variabel, Tipe Data, Percabangan & Perulangan</h3>
                    <p class="text-xs text-slate-600 leading-relaxed">Ingat: fungsi <code>input()</code> selalu menghasilkan teks (<code>str</code>). Ubah ke <code>int()</code> atau <code>float()</code> sebelum melakukan operasi hitung atau perbandingan angka.</p>
                    <div class="bg-slate-900 text-emerald-300 rounded-xl p-3.5 font-mono text-xs overflow-x-auto">
                        <pre class="leading-relaxed">skor = int(input("Skor: "))  # Konversi tipe data
if skor >= 90:
    predikat = "A"
elif skor >= 75:             # Urutkan dari besar ke kecil
    predikat = "B"
else:
    predikat = "C"

for i in range(1, 4):        # Mengulang 1, 2, 3
    print("Percobaan ke-", i)</pre>
                    </div>
                    <div class="text-[11px] text-slate-500 bg-slate-50 p-2.5 rounded-lg border border-slate-200/70">
                        <strong>Operator Penting:</strong> <code>==</code> (sama dengan), <code>!=</code> (tidak sama), <code>%</code> (sisa bagi/modulo), <code>//</code> (bagi bulat).
                    </div>
                </div>

                <!-- TP.3 Card -->
                <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-3">
                    <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                        <span class="px-2.5 py-1 rounded-lg bg-sky-50 text-sky-700 border border-sky-200 text-xs font-bold">TP.3 — Pengolahan Data List</span>
                        <i data-lucide="list-ordered" class="w-4 h-4 text-sky-600"></i>
                    </div>
                    <h3 class="font-bold text-slate-900 text-sm">Menghitung Jumlah, Rata-rata & Nilai Terbesar</h3>
                    <p class="text-xs text-slate-600 leading-relaxed"><code>list</code> menyimpan banyak data dalam satu variabel terurut (indeks dimulai dari <code>0</code>). Gunakan perulangan atau fungsi bawaan Python untuk mengolahnya.</p>
                    <div class="bg-slate-900 text-emerald-300 rounded-xl p-3.5 font-mono text-xs overflow-x-auto">
                        <pre class="leading-relaxed">nilai = [78, 85, 92, 80, 90]

total = sum(nilai)                # Jumlah seluruh elemen
rata_rata = total / len(nilai)    # Rata-rata data
terbesar = max(nilai)             # Nilai terbesar

# Pola manual dengan loop:
maks = nilai[0]
for n in nilai:
    if n > maks:
        maks = n</pre>
                    </div>
                    <div class="text-[11px] text-slate-500 bg-slate-50 p-2.5 rounded-lg border border-slate-200/70">
                        <strong>Tips:</strong> Hindari memberi nama variabel <code>list</code> atau <code>sum</code> agar tidak menimpa fungsi bawaan Python.
                    </div>
                </div>

                <!-- TP.4 Card -->
                <div class="bg-white rounded-2xl border border-slate-200 p-5 shadow-sm space-y-3">
                    <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                        <span class="px-2.5 py-1 rounded-lg bg-rose-50 text-rose-700 border border-rose-200 text-xs font-bold">TP.4 — Panduan Membaca Error & Debugging</span>
                        <i data-lucide="stethoscope" class="w-4 h-4 text-rose-600"></i>
                    </div>
                    <h3 class="font-bold text-slate-900 text-sm">Kamus Pesan Kesalahan & Strategi Tracing</h3>
                    <ul class="text-xs text-slate-700 space-y-2 leading-relaxed">
                        <li class="p-2 rounded-lg bg-rose-50/60 border border-rose-100">
                            <strong class="text-rose-800">SyntaxError:</strong> Aturan penulisan salah (misal lupa tanda titik dua <code>:</code> setelah <code>if/for/while</code> atau kurung tidak lengkap).
                        </li>
                        <li class="p-2 rounded-lg bg-amber-50/60 border border-amber-100">
                            <strong class="text-amber-800">IndentationError:</strong> Spasi menjorok ke dalam di bawah blok <code>:</code> tidak sejajar (gunakan 4 spasi).
                        </li>
                        <li class="p-2 rounded-lg bg-sky-50/60 border border-sky-100">
                            <strong class="text-sky-800">TypeError / ValueError:</strong> Tipe data tidak cocok (misal membandingkan <code>str</code> dengan <code>int</code>) atau konversi teks bukan angka ke <code>int()</code>.
                        </li>
                        <li class="p-2 rounded-lg bg-violet-50/60 border border-violet-100">
                            <strong class="text-violet-800">Logic Error (Tanpa Error, Hasil Salah):</strong> Gunakan <code>print("cek:", variabel)</code> di dalam alur program untuk melacak perubahan nilai.
                        </li>
                    </ul>
                </div>

            </div>
        </section>

    </main>

    <!-- Footer -->
    <footer class="bg-white border-t border-slate-200 py-4 mt-10">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-slate-500">
            <p><strong>AlgoMentor</strong> — Ekosistem Pembelajaran Algoritma & Python Berbasis Scaffolding Pedagogis.</p>
            <p>Ditenagai oleh Gemini AI</p>
        </div>
    </footer>

    <script>
        // =========================================================================
        // 1. STATE & DATA AWAL APLIKASI
        // =========================================================================
        const apiKey = ""; // Disediakan otomatis oleh lingkungan runtime

        let currentSoalSet = [
            {
                level: "Level 1 — Dasar (TP.1 & TP.2)",
                badgeColor: "emerald",
                judul: "Algoritma & Program Diskon Jajan Kantin",
                deskripsi: "(TP.1) Tuliskan langkah pseudocode singkat, lalu (TP.2) buatlah program Python yang menerima input total belanja (`total`). Jika total belanja >= 50000, berikan diskon 10% dan cetak harga akhir. Jika kurang, cetak total belanja tanpa diskon.",
                kunci: "# Pseudocode: INPUT total -> JIKA total >= 50000 MAKA bayar = total * 0.9 SELAIN ITU bayar = total -> CETAK bayar\ntotal = int(input('Total: '))\nif total >= 50000:\n    bayar = total - (total * 0.10)\nelse:\n    bayar = total\nprint(bayar)",
                rubrik: "1. Pseudocode alur percabangan runtut [TP.1] (25%)\n2. Konversi input ke int/float & kondisi >= 50000 tepat [TP.2] (45%)\n3. Perhitungan diskon 10% dan output akurat (30%)"
            },
            {
                level: "Level 2 — Menengah (TP.2)",
                badgeColor: "amber",
                judul: "Voucher Makan Siang Bertingkat",
                deskripsi: "(TP.2) Kantin memberikan diskon bertingkat: belanja >= 100000 mendapat diskon 20%, belanja 50000 s.d. 99999 mendapat diskon 10%, dan di bawah 50000 tidak mendapat diskon. Cetak kategori voucher dan total yang harus dibayar.",
                kunci: "total = int(input('Total: '))\nif total >= 100000:\n    diskon = 0.20\nelif total >= 50000:\n    diskon = 0.10\nelse:\n    diskon = 0\nprint('Bayar:', total * (1 - diskon))",
                rubrik: "1. Urutan evaluasi kondisi dari batas tertinggi ke terendah [TP.2] (40%)\n2. Penggunaan elif yang efisien tanpa tumpang tindih (30%)\n3. Output kategori dan nominal akhir sesuai (30%)"
            },
            {
                level: "Level 3 — Tantangan (TP.2 & TP.3)",
                badgeColor: "rose",
                judul: "Rekap Transaksi Harian Kantin dengan List",
                deskripsi: "(TP.3) Simpan daftar 5 nominal transaksi kantin ke dalam sebuah `list`, misalnya `[45000, 60000, 120000, 30000, 75000]`. Gunakan perulangan untuk menghitung total pemasukan, rata-rata transaksi, transaksi terbesar, serta jumlah transaksi yang mendapat diskon (>= 50000).",
                kunci: "transaksi = [45000, 60000, 120000, 30000, 75000]\ntotal = 0\nterbesar = transaksi[0]\ndapat_diskon = 0\nfor t in transaksi:\n    total += t\n    if t > terbesar:\n        terbesar = t\n    if t >= 50000:\n        dapat_diskon += 1\nprint('Total:', total, 'Rata-rata:', total/len(transaksi), 'Max:', terbesar, 'Diskon:', dapat_diskon)",
                rubrik: "1. Inisialisasi dan penelusuran list dengan loop [TP.3] (40%)\n2. Akumulasi jumlah, rata-rata, dan nilai terbesar akurat [TP.3] (35%)\n3. Pencacahan syarat percabangan di dalam loop [TP.2] (25%)"
            }
        ];

        // Data Kasus Detektif Bug (Fitur 2 - TP.4)
        const bugCases = [
            {
                title: "Kasus #1: Kasir Kantin Gagal Menghitung Diskon",
                tp: "TP.2 & TP.4",
                story: "Raka menulis program untuk memberi diskon 10% jika belanja di atas Rp50.000. Namun saat dijalankan dengan input 60000, Python memunculkan error dan perhitungan persentasenya juga keliru.",
                traceback: `File "investigasi_bug.py", line 2\n    if total > 50000\n                    ^\nSyntaxError: expected ':'\n(Catatan: Setelah ':' ditambahkan, muncul TypeError: '>' not supported between instances of 'str' and 'int')`,
                buggyCode: `total = input("Masukkan total belanja: ")\nif total > 50000\n    diskon = total * 10\n    bayar = total - diskon\n    print("Total bayar:", bayar)\nelse:\n    print("Total bayar:", total)`,
                traces: [
                    { baris: "Baris 1", varState: 'total = "60000" (str)', status: "Tipe data masih teks (str), bukan angka" },
                    { baris: "Baris 2", varState: 'if "60000" > 50000', status: "Error: lupa ':' dan beda tipe data" },
                    { baris: "Baris 3", varState: "diskon = total * 10", status: "Logika salah: 10% seharusnya * 0.10" }
                ],
                validate: (code) => {
                    const hasInt = /int\s*\(\s*input|float\s*\(\s*input/.test(code);
                    const hasColon = /if\s+.*50000\s*:/.test(code);
                    const hasProperPct = /0\.1|10\s*\/\s*100/.test(code);
                    if (hasInt && hasColon && hasProperPct) {
                        return { ok: true, msg: "Luar biasa! Kamu berhasil memperbaiki 3 bug sekaligus: (1) menambahkan titik dua ':' pada header if, (2) mengonversi input ke int/float, dan (3) memperbaiki rumus diskon 10% (0.10)." };
                    }
                    let missing = [];
                    if (!hasColon) missing.push("tanda titik dua ':' di akhir baris kondisi if");
                    if (!hasInt) missing.push("konversi tipe data int() atau float() pada input()");
                    if (!hasProperPct) missing.push("rumus persentase 10% (gunakan 0.10 atau 10/100, bukan * 10)");
                    return { ok: false, msg: "Program masih memiliki kendala. Periksa kembali: " + missing.join("; ") + "." };
                }
            },
            {
                title: "Kasus #2: Rata-rata & Nilai Tertinggi List Nilai Ujian",
                tp: "TP.3 & TP.4",
                story: "Program ini bertujuan menghitung rata-rata dan nilai terbesar dari list nilai kelas. Program berjalan tanpa crash, tetapi hasil rata-rata dan nilai terbesarnya selalu salah!",
                traceback: `Tidak ada pesan crash (Logic Error / Silent Bug).\nInput list: [70, 85, 90, 65]\nOutput Program: Rata-rata = 16.25, Terbesar = 0 (Seharusnya: Rata-rata = 77.5, Terbesar = 90)`,
                buggyCode: `nilai_kelas = [70, 85, 90, 65]\nterbesar = 0\nfor n in nilai_kelas:\n    total = 0\n    total = total + n\n    if n < terbesar:\n        terbesar = n\n\nrata_rata = total / len(nilai_kelas)\nprint("Rata-rata:", rata_rata)\nprint("Terbesar:", terbesar)`,
                traces: [
                    { baris: "Baris 4", varState: "total = 0 (di dalam loop)", status: "Bug: total di-reset menjadi 0 setiap iterasi!" },
                    { baris: "Baris 6", varState: "if n < terbesar:", status: "Bug: tanda '<' mencari nilai terkecil, bukan terbesar" },
                    { baris: "Baris 9", varState: "total = 65 (hanya elemen akhir)", status: "65 / 4 = 16.25 (salah)" }
                ],
                validate: (code) => {
                    const totalBeforeLoop = /total\s*=\s*0[\s\S]*for\s+n\s+in\s+nilai_kelas/.test(code);
                    const totalNotInside = !/for\s+n\s+in\s+nilai_kelas\s*:\s*\n\s+total\s*=\s*0/.test(code);
                    const greaterCheck = /if\s+n\s*>\s*terbesar|max\s*\(\s*nilai_kelas\s*\)/.test(code);
                    if (totalBeforeLoop && totalNotInside && greaterCheck) {
                        return { ok: true, msg: "Tepat sekali! Variabel akumulator 'total = 0' sudah diletakkan sebelum perulangan for dan operator perbandingan sudah menggunakan '>' untuk mencari nilai terbesar." };
                    }
                    let missing = [];
                    if (!totalBeforeLoop || !totalNotInside) missing.push("letakkan 'total = 0' di luar (sebelum) blok perulangan for agar tidak ter-reset setiap putaran");
                    if (!greaterCheck) missing.push("perbaiki operator perbandingan untuk mencari nilai terbesar ('n > terbesar')");
                    return { ok: false, msg: "Belum sepenuhnya tepat. Telusuri kembali: " + missing.join("; ") + "." };
                }
            },
            {
                title: "Kasus #3: Perulangan Hitung Mundur Roket Macet",
                tp: "TP.2 & TP.4",
                story: "Program hitung mundur dari 5 ke 1 terjebak dalam perulangan tanpa henti (infinite loop) saat dijalankan.",
                traceback: `Output Konsol:\n5\n5\n5\n... (Program macet / Time Limit Exceeded — Infinite Loop)`,
                buggyCode: `hitungan = 5\nwhile hitungan > 0:\n    print(hitungan)\n    hitungan = hitungan + 1\nprint("Meluncur!")`,
                traces: [
                    { baris: "Iterasi 1", varState: "hitungan = 5 (> 0 True)", status: "Mencetak 5, lalu hitungan menjadi 6" },
                    { baris: "Iterasi 2", varState: "hitungan = 6 (> 0 True)", status: "Mencetak 6, nilai makin menjauhi 0!" },
                    { baris: "Kesimpulan", varState: "Kondisi hitungan > 0 selalu True", status: "Perlu pengurangan (- 1), bukan (+ 1)" }
                ],
                validate: (code) => {
                    const decrements = /hitungan\s*=\s*hitungan\s*-\s*1|hitungan\s*-=\s*1/.test(code);
                    if (decrements) {
                        return { ok: true, msg: "Mantap! Dengan mengurangi variabel pencacah (hitungan -= 1), kondisi while hitungan > 0 akan berhenti tepat setelah angka 1." };
                    }
                    return { ok: false, msg: "Perulangan masih berjalan tanpa henti. Pastikan nilai 'hitungan' berkurang 1 setiap kali perulangan berjalan." };
                }
            }
        ];

        // Log Miskonsepsi Murid (Data Awal + Bertambah Real-time dari Tab B)
        let misconceptionLogs = [
            {
                id: 1,
                murid: "Alya Zahra",
                tp: "TP.2 & TP.4",
                soal: "Diskon Jajan Kantin",
                kategori: "Tipe Data Input (str vs int)",
                kode: 'total = input("Total: ")\nif total >= 50000:',
                diagnosis: "Membandingkan string hasil input() langsung dengan integer 50000 sehingga memicu TypeError.",
                rekomendasi: "Remedial TP.2: Latih konversi int(input()) & pengecekan type()."
            },
            {
                id: 2,
                murid: "Dimas Saputra",
                tp: "TP.2",
                soal: "Diskon Jajan Kantin",
                kategori: "Tipe Data Input (str vs int)",
                kode: 'belanja = input()\ndiskon = belanja * 0.1',
                diagnosis: "Mengalikan string input dengan float 0.1 karena lupa melakukan type casting.",
                rekomendasi: "Remedial TP.2: Berikan latihan konversi eksplisit input numerik."
            },
            {
                id: 3,
                murid: "Nadia Putri",
                tp: "TP.1 & TP.2",
                soal: "Voucher Makan Siang Bertingkat",
                kategori: "Logika Urutan Kondisi (if-elif)",
                kode: 'if total >= 50000:\n    ...\nelif total >= 100000:',
                diagnosis: "Meletakkan syarat >= 50000 sebelum >= 100000 sehingga cabang 100000 tidak pernah tercapai.",
                rekomendasi: "Pengayaan TP.1–TP.3: Gunakan garis bilangan rentang syarat & lanjut ke soal List."
            },
            {
                id: 4,
                murid: "Bima Nugraha",
                tp: "TP.4",
                soal: "Diskon Jajan Kantin",
                kategori: "Sintaks Blok & Titik Dua (:)",
                kode: 'if total > 50000\n    bayar = total * 0.9',
                diagnosis: "Lupa menuliskan tanda titik dua (:) di akhir pernyataan kondisi if.",
                rekomendasi: "Remedial TP.4: Latih membaca pesan SyntaxError di Detektif Bug."
            }
        ];

        // =========================================================================
        // 2. UTILITAS UI & NAVIGASI
        // =========================================================================
        function switchTab(tabId) {
            document.querySelectorAll('.tab-view').forEach(el => el.classList.add('hidden'));
            document.getElementById(`view-${tabId}`).classList.remove('hidden');

            document.querySelectorAll('.nav-btn').forEach(btn => {
                btn.classList.remove('bg-white', 'text-brand-700', 'shadow-sm');
                btn.classList.add('text-slate-600');
            });
            const activeBtn = document.getElementById(`tab-${tabId}`);
            activeBtn.classList.add('bg-white', 'text-brand-700', 'shadow-sm');
            activeBtn.classList.remove('text-slate-600');

            if (tabId === 'guru-analitik') {
                renderMisconceptionAnalytics();
            }
        }

        function showToast(message, type = 'success') {
            const container = document.getElementById('toast-container');
            const toast = document.createElement('div');
            const colors = type === 'error'
                ? 'bg-rose-600 text-white'
                : 'bg-slate-900 text-white';
            toast.className = `${colors} px-4 py-3 rounded-xl shadow-lg text-xs font-medium flex items-center gap-2 transition-all transform translate-y-2 opacity-0`;
            toast.innerHTML = `<i data-lucide="${type === 'error' ? 'alert-circle' : 'check-circle'}" class="w-4 h-4 shrink-0"></i><span>${message}</span>`;
            container.appendChild(toast);
            lucide.createIcons();

            requestAnimationFrame(() => {
                toast.classList.remove('translate-y-2', 'opacity-0');
            });

            setTimeout(() => {
                toast.classList.add('opacity-0', 'translate-y-2');
                setTimeout(() => toast.remove(), 300);
            }, 3200);
        }

        function setKonteks(val) {
            document.getElementById('input-konteks').value = val;
        }

        // =========================================================================
        // 3. GEMINI API HELPER DENGAN EXPONENTIAL BACKOFF
        // =========================================================================
        async function callGeminiJSON(promptText, systemInstructionText, responseSchema) {
            const apiUrl = `https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent?key=${apiKey}`;
            const payload = {
                contents: [{ parts: [{ text: promptText }] }],
                systemInstruction: { parts: [{ text: systemInstructionText }] },
                generationConfig: {
                    responseMimeType: "application/json",
                    responseSchema: responseSchema
                }
            };

            const delays = [1000, 2000, 4000, 8000];
            for (let attempt = 0; attempt <= delays.length; attempt++) {
                try {
                    const response = await fetch(apiUrl, {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(payload)
                    });

                    if (!response.ok) {
                        throw new Error(`HTTP error ${response.status}`);
                    }

                    const result = await response.json();
                    const rawText = result?.candidates?.[0]?.content?.parts?.[0]?.text;
                    if (!rawText) throw new Error("Respons AI kosong");
                    return JSON.parse(rawText);
                } catch (err) {
                    if (attempt === delays.length) throw err;
                    await new Promise(res => setTimeout(res, delays[attempt]));
                }
            }
        }

        // =========================================================================
        // 4. FITUR (A): RENDER, GENERATE & SUNTING SOAL BERJENJANG
        // =========================================================================
        function renderSoalCards() {
            const container = document.getElementById('soal-cards-container');
            container.innerHTML = '';

            const colorMap = {
                emerald: { badge: 'bg-emerald-50 text-emerald-700 border-emerald-200', border: 'border-slate-200' },
                amber: { badge: 'bg-amber-50 text-amber-700 border-amber-200', border: 'border-slate-200' },
                rose: { badge: 'bg-rose-50 text-rose-700 border-rose-200', border: 'border-slate-200' }
            };

            currentSoalSet.forEach((item, idx) => {
                const style = colorMap[item.badgeColor] || colorMap.emerald;
                const card = document.createElement('div');
                card.className = `bg-white rounded-2xl border ${style.border} p-5 shadow-sm space-y-4 transition hover:border-brand-300`;
                card.innerHTML = `
                    <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-3">
                        <div class="flex items-center gap-2.5">
                            <span class="px-2.5 py-1 rounded-lg text-xs font-bold border ${style.badge}">${item.level}</span>
                            <input type="text" value="${escapeHtml(item.judul)}" onchange="updateSoalField(${idx}, 'judul', this.value)" class="font-bold text-slate-900 text-sm sm:text-base bg-transparent border-b border-transparent hover:border-slate-300 focus:border-brand-500 focus:outline-none px-1">
                        </div>
                        <span class="text-[11px] text-slate-400 flex items-center gap-1">
                            <i data-lucide="pencil" class="w-3 h-3"></i> Dapat disunting
                        </span>
                    </div>

                    <!-- Deskripsi Soal -->
                    <div>
                        <label class="block text-[11px] font-semibold uppercase tracking-wider text-slate-500 mb-1">Narasi Soal (Untuk Murid)</label>
                        <textarea rows="3" onchange="updateSoalField(${idx}, 'deskripsi', this.value)" class="w-full rounded-xl border border-slate-200 bg-slate-50/70 focus:bg-white p-3 text-xs sm:text-sm text-slate-800 leading-relaxed focus:border-brand-500 focus:outline-none transition">${escapeHtml(item.deskripsi)}</textarea>
                    </div>

                    <!-- Kunci & Rubrik Grid -->
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <div>
                            <label class="block text-[11px] font-semibold uppercase tracking-wider text-slate-500 mb-1">Kunci Jawaban Python (Khusus Guru)</label>
                            <textarea rows="5" spellcheck="false" onchange="updateSoalField(${idx}, 'kunci', this.value)" class="w-full rounded-xl border border-slate-800 bg-slate-900 text-emerald-300 code-editor p-3 text-xs leading-relaxed focus:border-brand-500 focus:outline-none">${escapeHtml(item.kunci)}</textarea>
                        </div>
                        <div>
                            <label class="block text-[11px] font-semibold uppercase tracking-wider text-slate-500 mb-1">Rubrik Penilaian Singkat</label>
                            <textarea rows="5" onchange="updateSoalField(${idx}, 'rubrik', this.value)" class="w-full rounded-xl border border-slate-200 bg-amber-50/40 focus:bg-white p-3 text-xs text-slate-700 leading-relaxed focus:border-brand-500 focus:outline-none">${escapeHtml(item.rubrik)}</textarea>
                        </div>
                    </div>
                `;
                container.appendChild(card);
            });

            populateMuridSoalSelector();
            lucide.createIcons();
        }

        function updateSoalField(index, field, value) {
            currentSoalSet[index][field] = value;
        }

        function saveEditedSoal() {
            populateMuridSoalSelector();
            showToast('Perubahan soal, kunci, dan rubrik berhasil disimpan & diterbitkan ke Lab Murid!');
        }

        async function generateSoalSet() {
            const tpFokus = document.getElementById('input-tp').value;
            const topik = document.getElementById('input-topik').value;
            const tingkat = document.getElementById('input-tingkat').value;
            const konteks = document.getElementById('input-konteks').value.trim() || 'Kehidupan Sehari-hari';

            const btn = document.getElementById('btn-generate-soal');
            const loading = document.getElementById('soal-loading');
            const container = document.getElementById('soal-cards-container');

            btn.disabled = true;
            btn.classList.add('opacity-70');
            loading.classList.remove('hidden');
            container.classList.add('hidden');

            const systemPrompt = `Anda adalah pakar kurikulum pemrograman Python dan pedagogi ilmu komputer di Indonesia.
Tugas Anda menyusun 3 soal pemrograman Python berjenjang (Level 1 — Dasar, Level 2 — Menengah, Level 3 — Tantangan) dalam Bahasa Indonesia yang jelas, kontekstual, dan selaras dengan Tujuan Pembelajaran:
- TP.1: Menyusun algoritma sederhana (pseudocode/diagram alir) dengan struktur sekuensial, percabangan, dan perulangan.
- TP.2: Menerjemahkan algoritma ke program Python terstruktur (variabel, tipe data, input/output, operator, if-elif-else, for/while).
- TP.3: Menggunakan list untuk menyimpan dan mengolah sekumpulan data sederhana (jumlah, rata-rata, nilai terbesar).
Cantumkan label TP yang relevan pada field 'level' dan pastikan kunci jawaban Python serta rubrik penilaian singkat sangat jelas untuk ditinjau guru.`;

            const userPrompt = `Susun set soal berjenjang untuk:
- Fokus Tujuan Pembelajaran: ${tpFokus}
- Topik: ${topik}
- Tingkat: ${tingkat}
- Konteks Dunia Nyata: ${konteks}`;

            const schema = {
                type: "ARRAY",
                items: {
                    type: "OBJECT",
                    properties: {
                        level: { type: "STRING" },
                        judul: { type: "STRING" },
                        deskripsi: { type: "STRING" },
                        kunci: { type: "STRING" },
                        rubrik: { type: "STRING" }
                    },
                    required: ["level", "judul", "deskripsi", "kunci", "rubrik"]
                }
            };

            try {
                const generated = await callGeminiJSON(userPrompt, systemPrompt, schema);
                const badges = ['emerald', 'amber', 'rose'];
                currentSoalSet = generated.slice(0, 3).map((item, i) => ({
                    ...item,
                    badgeColor: badges[i] || 'emerald'
                }));
                document.getElementById('soal-header-title').textContent = `Set Soal (${tpFokus.split(':')[0]}): ${topik} — ${konteks}`;
                renderSoalCards();
                showToast('Set soal berjenjang selaras TP.1–TP.3 berhasil disusun!');
            } catch (error) {
                showToast('Gagal terhubung ke AI. Menampilkan set soal cadangan.', 'error');
            } finally {
                btn.disabled = false;
                btn.classList.remove('opacity-70');
                loading.classList.add('hidden');
                container.classList.remove('hidden');
            }
        }

        // =========================================================================
        // 4B. FITUR 2: DETEKTIF BUG (TP.4 DEBUGGING & TRACING)
        // =========================================================================
        function loadBugCase() {
            const idx = parseInt(document.getElementById('bug-case-selector').value || "0", 10);
            const c = bugCases[idx];
            if (!c) return;

            document.getElementById('bug-title').textContent = c.title;
            document.getElementById('bug-tp-badge').textContent = c.tp;
            document.getElementById('bug-story').textContent = c.story;
            document.getElementById('bug-traceback').textContent = c.traceback;
            document.getElementById('bug-editor').value = c.buggyCode;

            const tbody = document.getElementById('bug-trace-tbody');
            tbody.innerHTML = '';
            c.traces.forEach(t => {
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td class="py-2 px-3 font-mono font-semibold text-slate-700 whitespace-nowrap">${escapeHtml(t.baris)}</td>
                    <td class="py-2 px-3 font-mono text-brand-700">${escapeHtml(t.varState)}</td>
                    <td class="py-2 px-3 text-slate-600">${escapeHtml(t.status)}</td>
                `;
                tbody.appendChild(tr);
            });

            const resBox = document.getElementById('bug-result-content');
            resBox.className = "text-xs sm:text-sm text-slate-600 bg-slate-50 p-3.5 rounded-xl border border-slate-200/80 leading-relaxed";
            resBox.innerHTML = `Perbaiki kode di editor kiri lalu klik <strong>"Uji & Verifikasi Perbaikan"</strong> untuk memeriksa apakah alur logika dan output sudah bebas bug.`;
        }

        function resetBugCaseCode() {
            loadBugCase();
            showToast('Kode kasus Detektif Bug dikembalikan ke kondisi awal.');
        }

        function verifyBugFix() {
            const idx = parseInt(document.getElementById('bug-case-selector').value || "0", 10);
            const c = bugCases[idx];
            const userCode = document.getElementById('bug-editor').value;
            const result = c.validate(userCode);

            const resBox = document.getElementById('bug-result-content');
            if (result.ok) {
                resBox.className = "text-xs sm:text-sm text-emerald-900 bg-emerald-50 p-3.5 rounded-xl border border-emerald-200 leading-relaxed font-medium";
                resBox.innerHTML = `<div class="flex items-start gap-2"><i data-lucide="check-circle-2" class="w-5 h-5 text-emerald-600 shrink-0 mt-0.5"></i><span>${escapeHtml(result.msg)}</span></div>`;
                showToast('Selamat! Kasus Detektif Bug berhasil dipecahkan (TP.4 Tuntas).');
            } else {
                resBox.className = "text-xs sm:text-sm text-amber-900 bg-amber-50 p-3.5 rounded-xl border border-amber-200 leading-relaxed";
                resBox.innerHTML = `<div class="flex items-start gap-2"><i data-lucide="alert-circle" class="w-5 h-5 text-amber-600 shrink-0 mt-0.5"></i><span>${escapeHtml(result.msg)}</span></div>`;
                showToast('Masih ada bug tersisa. Cek hasil pengujian di panel kanan.', 'error');
            }
            lucide.createIcons();
        }

        function sendBugCodeToScaffolding() {
            const code = document.getElementById('bug-editor').value;
            document.getElementById('murid-code').value = code;
            switchTab('murid-lab');
            showToast('Kode dari Detektif Bug dipindahkan ke Pemandu Petunjuk Bertahap.');
        }

        // =========================================================================
        // 5. FITUR (B): PEMANDU MURID BERTAHAP (SCAFFOLDING TANPA JAWABAN LENGKAP)
        // =========================================================================
        function populateMuridSoalSelector() {
            const selector = document.getElementById('murid-soal-selector');
            const prevIndex = selector.value || "0";
            selector.innerHTML = '';
            currentSoalSet.forEach((s, idx) => {
                const opt = document.createElement('option');
                opt.value = idx;
                opt.textContent = `${s.level}: ${s.judul}`;
                selector.appendChild(opt);
            });
            selector.value = currentSoalSet[prevIndex] ? prevIndex : "0";
            selectMuridSoal();
        }

        function selectMuridSoal() {
            const idx = document.getElementById('murid-soal-selector').value || 0;
            const soal = currentSoalSet[idx];
            if (!soal) return;
            document.getElementById('murid-soal-judul').textContent = `${soal.level}: ${soal.judul}`;
            document.getElementById('murid-soal-deskripsi').textContent = soal.deskripsi;
        }

        function loadSampleBuggyCode() {
            document.getElementById('murid-code').value = `total = input("Masukkan total belanja: ")
if total > 50000
    diskon = total * 10
    bayar = total - diskon
    print("Total bayar:", bayar)
else:
    print("Total bayar:", total)`;
            showToast('Contoh kode bermasalah dimuat ke editor.');
        }

        function unlockHint(stepNumber) {
            if (stepNumber === 2) {
                document.getElementById('hint-step-2-locked').classList.add('hidden');
                document.getElementById('hint-step-2').classList.remove('hidden');
                document.getElementById('btn-unlock-2').classList.add('hidden');
                document.getElementById('hint-progress-badge').textContent = 'Tahap 2/3 Terbuka';
            } else if (stepNumber === 3) {
                // Pastikan tahap 2 juga terbuka jika murid langsung klik tahap 3
                unlockHint(2);
                document.getElementById('hint-step-3-locked').classList.add('hidden');
                document.getElementById('hint-step-3').classList.remove('hidden');
                document.getElementById('btn-unlock-3').classList.add('hidden');
                document.getElementById('hint-progress-badge').textContent = 'Tahap 3/3 Terbuka';
            }
        }

        async function analyzeStudentCode() {
            const code = document.getElementById('murid-code').value.trim();
            const muridNama = document.getElementById('murid-nama').value.trim() || 'Murid Anonim';
            const idx = document.getElementById('murid-soal-selector').value || 0;
            const soal = currentSoalSet[idx];

            if (!code) {
                showToast('Silakan tempelkan atau tulis kode Python terlebih dahulu.', 'error');
                return;
            }

            const btn = document.getElementById('btn-analisis-kode');
            const emptyState = document.getElementById('hint-empty');
            const loadingState = document.getElementById('hint-loading');
            const stepsContainer = document.getElementById('hint-steps-container');

            btn.disabled = true;
            btn.classList.add('opacity-70');
            emptyState.classList.add('hidden');
            stepsContainer.classList.add('hidden');
            loadingState.classList.remove('hidden');

            // Reset kunci tahap 2 & 3 untuk sesi analisis baru
            document.getElementById('hint-step-2-locked').classList.remove('hidden');
            document.getElementById('hint-step-2').classList.add('hidden');
            document.getElementById('btn-unlock-2').classList.remove('hidden');
            document.getElementById('hint-step-3-locked').classList.remove('hidden');
            document.getElementById('hint-step-3').classList.add('hidden');
            document.getElementById('btn-unlock-3').classList.remove('hidden');

            const systemPrompt = `Anda adalah AlgoMentor, tutor pemrograman Python Sokratik yang sabar.
ATURAN KETAT:
1. DILARANG KERAS memberikan jawaban lengkap atau memperbaiki seluruh kode murid secara langsung.
2. Berikan bimbingan dalam 3 lapisan bertahap:
   - tahap1_arah_berpikir: Pertanyaan pemantik & konsep logika yang perlu ditinjau ulang murid (tanpa menyebut baris kode spesifik).
   - tahap2_lokasi_masalah: Menunjukkan baris atau bagian ekspresi tertentu yang bermasalah dan mengapa (tanpa memberi kode pengganti langsung).
   - tahap3_contoh_serupa_teks & tahap3_contoh_serupa_kode: Contoh mini yang sangat singkat pada KONTEKS BERBEDA (misal menghitung skor atau umur, bukan konteks soal) yang mengilustrasikan pola sintaks/logika terkait.
3. Klasifikasikan kesalahan utama murid ke dalam satu kategori miskonsepsi singkat (misal: "Tipe Data Input (str vs int)", "Sintaks Blok & Titik Dua (:)", "Konversi Persentase & Aritmatika", "Logika Urutan Kondisi (if-elif)", "Indentasi Blok", atau "Sudah Tepat / Optimal") beserta diagnosis ringkas untuk laporan guru.`;

            const userPrompt = `Soal: ${soal.judul}
Deskripsi Soal: ${soal.deskripsi}

Kode Python Murid:
\`\`\`python
${code}
\`\`\``;

            const schema = {
                type: "OBJECT",
                properties: {
                    tahap1_arah_berpikir: { type: "STRING" },
                    tahap2_lokasi_masalah: { type: "STRING" },
                    tahap3_contoh_serupa_teks: { type: "STRING" },
                    tahap3_contoh_serupa_kode: { type: "STRING" },
                    tp_terkait: { type: "STRING" },
                    kategori_miskonsepsi: { type: "STRING" },
                    diagnosis_singkat_guru: { type: "STRING" },
                    rekomendasi_intervensi: { type: "STRING" }
                },
                required: [
                    "tahap1_arah_berpikir",
                    "tahap2_lokasi_masalah",
                    "tahap3_contoh_serupa_teks",
                    "tahap3_contoh_serupa_kode",
                    "tp_terkait",
                    "kategori_miskonsepsi",
                    "diagnosis_singkat_guru",
                    "rekomendasi_intervensi"
                ]
            };

            try {
                const res = await callGeminiJSON(userPrompt, systemPrompt, schema);

                document.getElementById('hint-step-1').textContent = res.tahap1_arah_berpikir;
                document.getElementById('hint-step-2').textContent = res.tahap2_lokasi_masalah;
                document.getElementById('hint-step-3-text').textContent = res.tahap3_contoh_serupa_teks;
                document.getElementById('hint-step-3-code').textContent = res.tahap3_contoh_serupa_kode;
                document.getElementById('detected-misconception-tag').textContent = `${res.kategori_miskonsepsi} (${res.tp_terkait})`;
                document.getElementById('hint-progress-badge').textContent = 'Tahap 1/3 Terbuka';

                // Catat ke analitik miskonsepsi guru jika ditemukan kesalahan
                if (!res.kategori_miskonsepsi.toLowerCase().includes('sudah tepat')) {
                    const snippet = code.split('\n').slice(0, 3).join('\n');
                    misconceptionLogs.unshift({
                        id: Date.now(),
                        murid: muridNama,
                        tp: res.tp_terkait || "TP.2 & TP.4",
                        soal: soal.judul,
                        kategori: res.kategori_miskonsepsi,
                        kode: snippet,
                        diagnosis: res.diagnosis_singkat_guru,
                        rekomendasi: res.rekomendasi_intervensi
                    });
                    document.getElementById('badge-miskonsepsi').textContent = misconceptionLogs.length;
                }

                loadingState.classList.add('hidden');
                stepsContainer.classList.remove('hidden');
                showToast('Petunjuk bertahap siap! Mulai dari Tahap 1.');
            } catch (err) {
                loadingState.classList.add('hidden');
                emptyState.classList.remove('hidden');
                showToast('Gagal menganalisis kode. Silakan coba beberapa saat lagi.', 'error');
            } finally {
                btn.disabled = false;
                btn.classList.remove('opacity-70');
            }
        }

        // =========================================================================
        // 6. FITUR (C): PENGELOMPOKAN & RANGKUMAN MISKONSEPSI GURU
        // =========================================================================
        function renderMisconceptionAnalytics() {
            // Kelompokkan berdasarkan kategori miskonsepsi
            const groups = {};
            misconceptionLogs.forEach(log => {
                if (!groups[log.kategori]) {
                    groups[log.kategori] = {
                        kategori: log.kategori,
                        count: 0,
                        muridList: [],
                        contohDiagnosis: log.diagnosis,
                        rekomendasi: log.rekomendasi
                    };
                }
                groups[log.kategori].count += 1;
                if (!groups[log.kategori].muridList.includes(log.murid)) {
                    groups[log.kategori].muridList.push(log.murid);
                }
            });

            const sortedGroups = Object.values(groups).sort((a, b) => b.count - a.count);
            const totalLogs = misconceptionLogs.length;

            // Render Cluster Cards
            const grid = document.getElementById('misconception-clusters-grid');
            grid.innerHTML = '';

            sortedGroups.forEach((grp, idx) => {
                const pct = Math.round((grp.count / totalLogs) * 100);
                const isTop = idx === 0;
                const card = document.createElement('div');
                card.className = `bg-white rounded-2xl border ${isTop ? 'border-rose-200 ring-1 ring-rose-100' : 'border-slate-200'} p-5 shadow-sm space-y-3`;
                card.innerHTML = `
                    <div class="flex items-start justify-between gap-2">
                        <div>
                            <div class="flex items-center gap-2">
                                <h4 class="font-bold text-slate-900 text-sm">${escapeHtml(grp.kategori)}</h4>
                                ${isTop ? '<span class="text-[10px] font-bold px-2 py-0.5 rounded-full bg-rose-100 text-rose-700">Prioritas Utama</span>' : ''}
                            </div>
                            <p class="text-xs text-slate-500 mt-0.5">${grp.count} temuan (${pct}% dari total kesalahan kelas)</p>
                        </div>
                        <span class="text-lg font-extrabold text-brand-700 bg-brand-50 px-3 py-1 rounded-xl border border-brand-100">${pct}%</span>
                    </div>

                    <!-- Progress bar -->
                    <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden">
                        <div class="h-full ${isTop ? 'bg-rose-500' : 'bg-brand-500'} rounded-full" style="width: ${pct}%"></div>
                    </div>

                    <p class="text-xs text-slate-700 leading-relaxed"><strong>Pola Kesalahan:</strong> ${escapeHtml(grp.contohDiagnosis)}</p>
                    
                    <div class="rounded-xl bg-slate-50 border border-slate-200/80 p-3 text-xs text-slate-700">
                        <span class="font-semibold text-emerald-700">Saran Tindak Lanjut Guru:</span> ${escapeHtml(grp.rekomendasi)}
                    </div>

                    <div class="flex flex-wrap items-center gap-1.5 pt-1">
                        <span class="text-[11px] text-slate-400">Murid terdampak:</span>
                        ${grp.muridList.map(m => `<span class="text-[11px] font-medium px-2 py-0.5 rounded-md bg-slate-100 text-slate-700">${escapeHtml(m)}</span>`).join('')}
                    </div>
                `;
                grid.appendChild(card);
            });

            // Render Detailed Log Table
            const tbody = document.getElementById('misconception-log-tbody');
            tbody.innerHTML = '';
            misconceptionLogs.forEach(log => {
                const tr = document.createElement('tr');
                tr.className = 'hover:bg-slate-50/80 transition';
                tr.innerHTML = `
                    <td class="py-3 px-4 font-semibold text-slate-800 whitespace-nowrap">${escapeHtml(log.murid)}</td>
                    <td class="py-3 px-4 whitespace-nowrap">
                        <span class="px-2 py-0.5 rounded bg-indigo-50 text-indigo-700 border border-indigo-200 font-semibold text-[11px]">${escapeHtml(log.tp || 'TP.2')}</span>
                    </td>
                    <td class="py-3 px-4">
                        <span class="inline-block px-2.5 py-1 rounded-lg text-[11px] font-semibold bg-rose-50 text-rose-700 border border-rose-200">${escapeHtml(log.kategori)}</span>
                    </td>
                    <td class="py-3 px-4">
                        <pre class="bg-slate-900 text-emerald-300 p-2 rounded-lg text-[11px] font-mono max-w-xs overflow-x-auto">${escapeHtml(log.kode)}</pre>
                    </td>
                    <td class="py-3 px-4 text-slate-600 leading-relaxed max-w-xs">
                        <div>${escapeHtml(log.diagnosis)}</div>
                        <div class="mt-1 text-[11px] font-medium text-emerald-700">${escapeHtml(log.rekomendasi)}</div>
                    </td>
                `;
                tbody.appendChild(tr);
            });
        }

        async function generateClassSummary() {
            const btn = document.getElementById('btn-ringkas-kelas');
            const summaryTextEl = document.getElementById('class-summary-text');

            btn.disabled = true;
            btn.classList.add('opacity-70');
            summaryTextEl.classList.add('animate-pulse-soft');

            const logRingkas = misconceptionLogs.map(l => `- ${l.murid} [${l.tp || 'TP.2'}] (${l.soal}): [${l.kategori}] ${l.diagnosis}`).join('\n');

            const systemPrompt = "Anda adalah konsultan pedagogi ilmu komputer. Rangkum data miskonsepsi pemrograman Python di kelas menjadi 1 paragraf padat dan sangat praktis bagi guru (maksimal 5 kalimat) yang secara eksplisit menyebut pemetaan ketercapaian TP.1–TP.4 serta rekomendasi pengelompokan murid untuk Remedial maupun Pengayaan.";
            const userPrompt = `Berikut adalah log miskonsepsi murid terbaru:\n${logRingkas}\n\nBuat rangkuman eksekutif ketercapaian TP dan rencana remedial/pengayaan untuk guru.`;

            const schema = {
                type: "OBJECT",
                properties: {
                    ringkasan_eksekutif: { type: "STRING" }
                },
                required: ["ringkasan_eksekutif"]
            };

            try {
                const res = await callGeminiJSON(userPrompt, systemPrompt, schema);
                summaryTextEl.textContent = res.ringkasan_eksekutif;
                showToast('Rangkuman strategi mengajar berhasil diperbarui!');
            } catch (err) {
                showToast('Gagal memperbarui rangkuman AI.', 'error');
            } finally {
                btn.disabled = false;
                btn.classList.remove('opacity-70');
                summaryTextEl.classList.remove('animate-pulse-soft');
            }
        }

        function escapeHtml(str) {
            if (!str) return '';
            return String(str)
                .replace(/&/g, '&amp;')
                .replace(/</g, '&lt;')
                .replace(/>/g, '&gt;')
                .replace(/"/g, '&quot;');
        }

        // Inisialisasi Awal
        window.addEventListener('DOMContentLoaded', () => {
            renderSoalCards();
            loadBugCase();
            renderMisconceptionAnalytics();
            lucide.createIcons();
        });
    </script>
</body>
</html>
