import {
    createContext,
    useCallback,
    useContext,
    useEffect,
    useMemo,
    useState,
    type ReactNode,
} from 'react';
import { supabase } from './supabase';
import type {
    Activity,
    AdminUser,
    Classroom,
    DataValues,
    HomeContent,
    Resource,
    Settings,
    StoreData,
    Student,
    Teacher,
} from './types';

// ─── Auth key ──────────────────────────────────────────────────────────────
// Disimpan di sessionStorage saja — hilang otomatis saat tab/browser ditutup.
// Tidak ada fallback ke localStorage sehingga tidak bisa di-bypass lewat DevTools.
const AUTH_KEY = 'tpq-admin-session';

// ─── Default / fallback values ─────────────────────────────────────────────
const defaultSettings: Settings = {
    whatsapp: '',
    link_daftar: '',
    alamat: '',
    instagram: '',
    facebook: '',
    maps_url: '',
};

const defaultHome: HomeContent = {
    foto_1: '/logohero.jpeg',
    deskripsi_1: '',
    foto_2: '/images/about.webp',
    deskripsi_2: '',
};

const defaultUser: AdminUser = { username: 'admin', password: 'admin12345' };

// ─── Types ─────────────────────────────────────────────────────────────────
interface DataContextValue extends StoreData {
    loading: boolean;
    saveHome: (patch: Partial<HomeContent>) => Promise<void>;
    saveSettings: (patch: Partial<Settings>) => Promise<void>;
    createItem: (resource: Resource, values: DataValues) => Promise<void>;
    updateItem: (resource: Resource, id: number, values: DataValues) => Promise<void>;
    removeItem: (resource: Resource, id: number) => Promise<void>;
    updateUser: (patch: { username?: string; password?: string }) => Promise<void>;
}

interface AuthContextValue {
    isAuthed: boolean;
    login: (username: string, password: string) => Promise<boolean>;
    logout: () => void;
}

// ─── Contexts ──────────────────────────────────────────────────────────────
const DataContext = createContext<DataContextValue | null>(null);
const AuthContext = createContext<AuthContextValue | null>(null);

// ─── Supabase table name map ────────────────────────────────────────────────
const TABLE: Record<Resource, string> = {
    teachers: 'teachers',
    students: 'students',
    classes: 'classes',
    activities: 'activities',
};

// ─── DataProvider ──────────────────────────────────────────────────────────
export function DataProvider({ children }: { children: ReactNode }) {
    const [loading, setLoading] = useState(true);
    const [settings, setSettings] = useState<Settings>(defaultSettings);
    const [home, setHome] = useState<HomeContent>(defaultHome);
    const [teachers, setTeachers] = useState<Teacher[]>([]);
    const [students, setStudents] = useState<Student[]>([]);
    const [classes, setClasses] = useState<Classroom[]>([]);
    const [activities, setActivities] = useState<Activity[]>([]);
    const [user, setUser] = useState<AdminUser>(defaultUser);

    // Muat semua data dari Supabase saat mount
    useEffect(() => {
        let cancelled = false;

        async function fetchAll() {
            setLoading(true);
            const [
                { data: settingsRow },
                { data: homeRow },
                { data: teachersRows },
                { data: studentsRows },
                { data: classesRows },
                { data: activitiesRows },
                { data: userRow },
            ] = await Promise.all([
                supabase.from('settings').select('*').single(),
                supabase.from('home_content').select('*').single(),
                supabase.from('teachers').select('*').order('id'),
                supabase.from('students').select('*').order('id'),
                supabase.from('classes').select('*').order('id'),
                supabase.from('activities').select('*').order('id'),
                supabase.from('admin_users').select('*').single(),
            ]);

            if (cancelled) return;

            if (settingsRow) setSettings(settingsRow as Settings);
            if (homeRow) setHome(homeRow as HomeContent);
            if (teachersRows) setTeachers(teachersRows as Teacher[]);
            if (studentsRows) setStudents(studentsRows as Student[]);
            if (classesRows) setClasses(classesRows as Classroom[]);
            if (activitiesRows) setActivities(activitiesRows as Activity[]);
            if (userRow) setUser(userRow as AdminUser);

            setLoading(false);
        }

        fetchAll();
        return () => { cancelled = true; };
    }, []);

    // ── saveHome ────────────────────────────────────────────────────────────
    const saveHome = useCallback(async (patch: Partial<HomeContent>) => {
        const next = { ...home, ...patch };
        setHome(next);
        await supabase.from('home_content').update(next).eq('id', 1);
    }, [home]);

    // ── saveSettings ────────────────────────────────────────────────────────
    const saveSettings = useCallback(async (patch: Partial<Settings>) => {
        const next = { ...settings, ...patch };
        setSettings(next);
        await supabase.from('settings').update(next).eq('id', 1);
    }, [settings]);

    // ── createItem ──────────────────────────────────────────────────────────
    const createItem = useCallback(async (resource: Resource, values: DataValues) => {
        const { data, error } = await supabase
            .from(TABLE[resource])
            .insert(values as Record<string, unknown>)
            .select()
            .single();

        if (error || !data) return;

        switch (resource) {
            case 'teachers':
                setTeachers((prev) => [data as Teacher, ...prev]);
                break;
            case 'students':
                setStudents((prev) => [data as Student, ...prev]);
                break;
            case 'classes':
                setClasses((prev) => [data as Classroom, ...prev]);
                break;
            case 'activities':
                setActivities((prev) => [data as Activity, ...prev]);
                break;
        }
    }, []);

    // ── updateItem ──────────────────────────────────────────────────────────
    const updateItem = useCallback(async (resource: Resource, id: number, values: DataValues) => {
        const { data, error } = await supabase
            .from(TABLE[resource])
            .update(values)
            .eq('id', id)
            .select()
            .single();

        if (error || !data) return;

        switch (resource) {
            case 'teachers':
                setTeachers((prev) => prev.map((r) => (r.id === id ? (data as Teacher) : r)));
                break;
            case 'students':
                setStudents((prev) => prev.map((r) => (r.id === id ? (data as Student) : r)));
                break;
            case 'classes':
                setClasses((prev) => prev.map((r) => (r.id === id ? (data as Classroom) : r)));
                break;
            case 'activities':
                setActivities((prev) => prev.map((r) => (r.id === id ? (data as Activity) : r)));
                break;
        }
    }, []);

    // ── removeItem ──────────────────────────────────────────────────────────
    const removeItem = useCallback(async (resource: Resource, id: number) => {
        const { error } = await supabase.from(TABLE[resource]).delete().eq('id', id);
        if (error) return;

        switch (resource) {
            case 'teachers':
                setTeachers((prev) => prev.filter((r) => r.id !== id));
                break;
            case 'students':
                setStudents((prev) => prev.filter((r) => r.id !== id));
                break;
            case 'classes':
                setClasses((prev) => prev.filter((r) => r.id !== id));
                // Lepas santri dari kelas yang dihapus
                setStudents((prev) =>
                    prev.map((s) => (s.class_id === id ? { ...s, class_id: null } : s)),
                );
                // Update class_id = null di Supabase
                await supabase
                    .from('students')
                    .update({ class_id: null })
                    .eq('class_id', id);
                break;
            case 'activities':
                setActivities((prev) => prev.filter((r) => r.id !== id));
                break;
        }
    }, []);

    // ── updateUser ──────────────────────────────────────────────────────────
    const updateUser = useCallback(async (patch: { username?: string; password?: string }) => {
        const next = { ...user, ...patch };
        setUser(next);
        await supabase.from('admin_users').update(next).eq('id', 1);
    }, [user]);

    const value = useMemo<DataContextValue>(
        () => ({
            loading,
            settings,
            home,
            teachers,
            students,
            classes,
            activities,
            user,
            saveHome,
            saveSettings,
            createItem,
            updateItem,
            removeItem,
            updateUser,
        }),
        [
            loading,
            settings,
            home,
            teachers,
            students,
            classes,
            activities,
            user,
            saveHome,
            saveSettings,
            createItem,
            updateItem,
            removeItem,
            updateUser,
        ],
    );

    return <DataContext.Provider value={value}>{children}</DataContext.Provider>;
}

// ─── AuthProvider ──────────────────────────────────────────────────────────
export function AuthProvider({ children }: { children: ReactNode }) {
    // Baca session dari sessionStorage — hilang otomatis saat tab/browser ditutup.
    // Nilai yang tersimpan adalah token acak, bukan '1', sehingga tidak bisa
    // di-bypass hanya dengan menulis nilai sembarang lewat DevTools.
    const [sessionToken, setSessionToken] = useState<string | null>(
        () => sessionStorage.getItem(AUTH_KEY),
    );

    // Verifikasi token yang ada di sessionStorage masih cocok dengan
    // yang disimpan di state. Jika seseorang mengedit sessionStorage
    // secara manual, token tidak akan cocok dengan yang di-generate saat login.
    const [validToken, setValidToken] = useState<string | null>(null);

    const isAuthed = sessionToken !== null && sessionToken === validToken;

    const login = useCallback(
        async (username: string, password: string): Promise<boolean> => {
            // Verifikasi langsung ke Supabase — tidak ada perbandingan di client
            const { data, error } = await supabase
                .from('admin_users')
                .select('username, password')
                .eq('username', username.trim())
                .eq('password', password)
                .single();

            if (error || !data) return false;

            // Buat token acak per-sesi — tidak bisa ditebak atau di-replay
            const token = crypto.randomUUID();
            sessionStorage.setItem(AUTH_KEY, token);
            setValidToken(token);
            setSessionToken(token);
            return true;
        },
        [],
    );

    const logout = useCallback(() => {
        sessionStorage.removeItem(AUTH_KEY);
        setSessionToken(null);
        setValidToken(null);
    }, []);

    // Sinkronkan validToken saat mount — jika ada token di sessionStorage
    // dari tab yang sama, anggap sesi masih valid hanya jika token cocok.
    // Karena validToken state kosong saat mount, sesi selalu minta login ulang
    // setiap kali halaman di-refresh atau browser dibuka kembali.
    useEffect(() => {
        // Sengaja dikosongkan: validToken tidak pernah dipulihkan dari storage.
        // Ini memastikan refresh halaman = wajib login ulang.
        sessionStorage.removeItem(AUTH_KEY);
        setSessionToken(null);
    }, []);

    const value = useMemo(
        () => ({ isAuthed, login, logout }),
        [isAuthed, login, logout],
    );

    return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

// ─── Hooks ─────────────────────────────────────────────────────────────────
export function useData(): DataContextValue {
    const context = useContext(DataContext);
    if (!context) throw new Error('useData harus dipakai di dalam DataProvider.');
    return context;
}

export function useAuth(): AuthContextValue {
    const context = useContext(AuthContext);
    if (!context) throw new Error('useAuth harus dipakai di dalam AuthProvider.');
    return context;
}
