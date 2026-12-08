const SUPABASE_URL = 'https://kkgipxeaqnkbivlrttpo.supabase.co';
const SUPABASE_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImtrZ2lweGVhcW5rYml2bHJ0dHBvIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTY3NDQxNTUsImV4cCI6MjExMjMyMDE1NX0.Js-vVZ9sjmlwH7VuW4vNJppfnYp7o6Qe4hOGiw31Qic';

const firstNames = [
    'Ahmad','Muhammad','Aisyah','Fatimah','Bilal','Naufal','Salma','Yusuf','Zahra','Raka',
    'Nadia','Fikri','Anisa','Hasan','Husna','Ilham','Keysha','Lukman','Mutiara','Nabil',
    'Qanita','Rafif','Salwa','Syifa','Umar','Wafa','Zaid','Zulfa','Alifia','Arsyila',
    'Daniyal','Elsa','Hafiz','Ibrahim','Khalisa','Maulida','Naila','Raihan','Salsa','Tegar',
];

const secondNames = [
    'Fauzan','Rizki','Nur Fadilah','Azzahra','Abdul Ghani','Zaki','Kamila','Maulana','Aulia','Aditya',
    'Rahmawati','Ramadhan','Putri','Basri','Fitria','Saputra','Anindya','Hakim','Salsabila','Arkan',
    'Zhafira','Hidayat','Nabila','Faruq','Alfarizi','Amani','Rahma','Akbar','Aini','Pratama',
    'Khoirunnisa','Firdaus','Ramadhani','Safitri','Nugroho','Wibowo','Fadhil','Hamidah',"Ma'ruf",'Sholihah',
];

const classSizes = [31, 14, 16, 16, 22, 11];
const cities    = ['Bojonegoro','Tuban','Bojonegoro','Lamongan'];
const months    = ['Januari','Maret','Mei','Juli','September','November'];
const villages  = ['Tlogohaji','Sumberrejo','Tlogohaji','Sendangrejo'];

function buildStudents() {
    const rows = [];
    const usedNames = new Set();

    classSizes.forEach((size, classIndex) => {
        for (let i = 0; i < size; i++) {
            const index = rows.length;
            let nama = '';
            let attempt = 0;
            do {
                const first  = firstNames[(index + attempt) % firstNames.length];
                const second = secondNames[(index * 3 + attempt * 7) % secondNames.length];
                nama = `${first} ${second}`;
                attempt++;
            } while (usedNames.has(nama) && attempt < 200);

            usedNames.add(nama);
            rows.push({
                nama,
                ttl:      `${cities[index % 4]}, ${(index % 28) + 1} ${months[index % 6]} ${2013 + (index % 5)}`,
                alamat:   `${villages[index % 4]}, Sumberrejo`,
                class_id: classIndex + 1,
            });
        }
    });
    return rows;
}

const students = buildStudents();
console.log(`Total santri: ${students.length}`);

const res = await fetch(`${SUPABASE_URL}/rest/v1/students`, {
    method: 'POST',
    headers: {
        'apikey': SUPABASE_KEY,
        'Authorization': `Bearer ${SUPABASE_KEY}`,
        'Content-Type': 'application/json',
        'Prefer': 'return=minimal',
    },
    body: JSON.stringify(students),
});

if (res.ok) {
    console.log(`✅ ${students.length} santri berhasil dimasukkan ke Supabase.`);
} else {
    const err = await res.text();
    console.error(`❌ Gagal: ${res.status} ${err}`);
}
