# Supabase Setup — step by step (5 minute)

Website ka backend ab **Supabase** (free) par hai: database + photo storage.
Neeche wale steps sirf **ek dafa** karne hain.

## Step 1 — Free account + project
1. https://supabase.com kholein → **Start your project** → email/password se free account banayein (ya GitHub login)
2. **New project** banayein:
   - Name: jo marzi (e.g. `mz-portfolio`)
   - Database password: koi strong password set karein **aur note kar lein** (yeh sirf aapke kaam aayega)
   - Region: jo qareeb ho select kar lein (e.g. Mumbai / Singapore)
   - Project banne me 1–2 minute lagega

## Step 2 — Database schema chalain
1. Left menu me **SQL Editor** → **New query**
2. `supabase/schema.sql` file ka saara content copy karke paste karein
3. **Run** dabayein — "Success. No rows returned" aaye to database tayyar hai

## Step 3 — Admin user banayein
1. Left menu me **Authentication** → **Users** → **Add user**
2. Apna email aur password dein (yeh admin panel ka login hoga)
3. **Auto Confirm User** on kar dein → **Create user**

## Step 4 — URL aur key paste karein
1. Left menu me **Project Settings** (gear icon) → **API**
2. Wahan se **Project URL** aur **anon public** key copy karein
3. Repo ki file `supabase-config.js` me dono paste kar dein:
   ```js
   window.SUPABASE_CONFIG = {
     url: "https://your-project.supabase.co",
     anonKey: "eyJhbGciOi..."
   };
   ```
   > ⚠️ Sirf **anon public** key paste karein. **service_role** key kabhi
   > share/commit na karein — wo poori database ki master key hai.

## Step 5 — Admin panel use karein
1. Website kholein aur `/admin` par jayein (e.g. `your-site.com/admin`)
2. Step 3 wala email + password daal kar login karein
3. Yahan se: contact messages parhein/delete karein, photos upload karein
   (wo website par "Latest uploads" me nazar aayengi), uploads delete karein

## Note
- Jab tak config khaali hai, website WhatsApp fallback mode me chalti hai
  (contact form par WhatsApp number nazar aayega, gallery sections hide rahenge).
- `server.py` (Python/Flask version) ab sirf local alternative ke tor par
  repo me maujood hai — asal public backend Supabase hai.
