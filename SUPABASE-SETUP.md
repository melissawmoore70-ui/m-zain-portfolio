# Supabase Setup — Poori Detail Wali Guide (sirf ek dafa, 5–10 minute)

Ye guide is liye hai ke aapki website ka **backend + database** online ho jaye:
contact form ke messages save hon, aur aap admin panel se messages parh kar
photos upload kar sakein. Code saara tayyar hai — aapko sirf **apna free
Supabase account/project** banana hai aur 2 values (URL + anon key) deni hain.

---

## Pehle ye samajh lein (30 second)

- Aapki website **GitHub Pages** par chalti hai (sirf dikhne wali files).
- **Supabase** ek free online service hai jo database + photo storage deti hai.
- Jab koi visitor form bharta hai, website chupke se message Supabase ko bhej
  deti hai — wahan save ho jata hai. Aap `/admin` par login kar ke wo dekhte hain.
- Koi server nahi chalana parta, koi hosting free nahi khatam hoti (sleep/idle
  wala masla nahi), data permanent rehta hai.

---

## Step 1 — Free account aur project banayein

1. https://supabase.com kholein, upar **Start your project** par click karein.
2. Sign up page par 2 tareeqay hain:
   - **Continue with GitHub** (sab se asaan — aapka GitHub account pehle se hai,
     1 click me account ban jayega), ya
   - Email + password daal kar account banayein.
3. Dashboard khulne par **New project** (sabz button) par click karein.
4. Form me ye bharein:
   - **Name:** `mz-portfolio`
   - **Database Password:** koi strong password banayein (letters + numbers)
     **aur kahin note kar lein.** Ye database ki master chabi hai — baad me
     project dobara banane ke ilawa kahin use nahi hoti, lekin bhool jayein
     to project manage karna mushkil hoga.
   - **Region:** Pakistan ke sab se qareeb wala chunein — **Mumbai
     (ap-south-1)** ya **Singapore (ap-southeast-1)**. Is se website tez chalegi.
   - **Plan:** Free hi select rakhein (default).
5. **Create new project** dabayein. 1–2 minute lagega ("Provisioning...").
   Pura hone par project **Healthy** (sabz) nazar aayega. ✅

## Step 2 — Database schema chalain (tables + storage + security)

1. Left (gehra wala) menu me **SQL Editor** par click karein (database icon).
2. **New query** button dabayein — ek khaali editor khulega.
3. Is repo ki file **`supabase/schema.sql`** kholein (GitHub par bhi hai:
   repo → `supabase` folder → `schema.sql`), saara content copy karein aur
   editor me paste kar dein (Ctrl+V).
4. Neeche-right **Run** button dabayein (ya Ctrl+Enter).
5. Agar neechay **"Success. No rows returned"** aaye to kamyal hai. ✅
   Agar koi **red error** aaye to ghabrayein nahi — uska screenshot mujhe
   bhej dein, main bata dunga.
6. Ye 1 click kya banata hai:
   - 2 tables: **`messages`** (form ke messages) aur **`gallery`** (uploads)
   - 1 photo storage bucket: **`gallery`**
   - Security rules (Row Level Security):
     - Koi bhi visitor form se message bhej sakta hai aur gallery dekh sakta hai
     - Messages parhna/delete karna aur photos upload/delete karna **sirf aap**
       (login admin) kar sakte hain

## Step 3 — Admin user banayein (aapka panel login)

1. Left menu me **Authentication → Users** par jayein.
2. Upar right **Add user** dropdown → **Create new user**.
3. **Email:** apna asal email likhein (yehi admin login hoga).
   **Password:** koi strong password banayein aur note kar lein.
4. **Auto Confirm User** wala toggle **ON** kar dein (warna email
   confirmation ka chakkar parega).
5. **Create user** dabayein — Users list me aapka email nazar aaye to tayyar. ✅

## Step 4 — Project URL aur anon key copy karein (sab se ahem hissa)

1. Left menu ke neechay **Project Settings** (gear icon) → **API**.
2. **Project URL** copy karein — kuch is tarah hoga:
   `https://abcdefghijk.supabase.co`
3. **Project API keys** section me **anon public** wali lambi key
   (jo `eyJ...` se shuru hoti hai) copy karein.
4. ⚠️ Usi page par **service_role** key bhi hogi — **usay haath na lagayein,
   kabhi share/commit na karein.** Wo poore database ki master chabi hai.
5. Ye dono values dein — 2 tareeqay:
   - **A (asaan):** dono values yahan chat me bhej dein. Anon key public hoti
     hai — share karna safe hai, kyunke schema ki security rules usay limit
     rakhti hain. Main config me daal kar GitHub par push kar dunga.
   - **B (khud karein):** repo ki `supabase-config.js` file me paste karein:
     ```js
     window.SUPABASE_CONFIG = {
       url: "https://your-project.supabase.co",
       anonKey: "eyJhbGciOi..."
     };
     ```
     GitHub web par file khol kar pencil (edit) icon se bhi yehi kar sakte hain.

## Step 5 — Test karein ke sab chal raha hai

1. Live website kholein: https://melissawmoore70-ui.github.io/m-zain-portfolio/
   (kabhi kabhi naya version load hone me 1 minute lagta hai — refresh kar lein)
2. **Contact form test:** page ke end par contact section me naam, WhatsApp
   number, service aur message likh kar **Send message** dabayein.
   Kamyab ho to sabz message aayega: *"Message mil gaya!"*
3. **Admin test:** website ke URL ke end me `/admin` lagayein
   (maslan `.../m-zain-portfolio/admin`) — Step 3 wala email/password daalein.
4. **Messages:** apna test message list me nazar aana chahiye. Delete bhi test kar lein.
5. **Photo upload test:** title likhein, category chunein (maslan Photography),
   photo select karke **Upload** karein. Phir website ke Photography page par
   neechay **"Latest uploads"** section me wo photo dikhni chahiye. ✅

## Zaroori notes

- **Jab tak config khaali hai:** website WhatsApp fallback mode me chalti hai —
  form submit par WhatsApp number nazar aata hai aur gallery sections hide
  rehte hain. Site toot ti nahi, bas backend "on" nahi hota.
- **Free plan limits:** chhoti portfolio site ke liye saalon kafi hain
  (database aur storage dono free tier me bohot zyada hain is kaam ke liye).
  Agar project kisi haftay tak bilkul idle rahay to Supabase free project
  ko pause kar sakta hai — dashboard se 1 click me **Restore** ho jata hai.
- **Passwords:** database password aur admin password kahin mehfooz note kar lein.
  Mujhe bhejne ki zaroorat nahi — sirf URL + anon key bhejni hai.
- **Python backend (`server.py`)** repo me sirf local alternative ke tor par
  maujood hai. Asal public backend **Supabase** hai.

## Kahin atak jayein to?

Har step ka **screenshot** mujhe bhej dein — main bata dunga ke kahan click
karna hai. Error message aaye to wo bhi bhej dein. Agar `schema.sql` copy
karne me mushkil ho to keh dein, main uska content yahan chat me bhi de dunga.
