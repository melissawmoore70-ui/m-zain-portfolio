-- ============================================================
--  Muhammad Zain portfolio — Supabase database schema
--  Supabase dashboard -> SQL Editor -> New query -> ye pura
--  paste kar ke "Run" kar dein. Bas, database tayyar.
-- ============================================================

-- Tables (agar dobara chalain to bhi masla nahi hoga)
create table if not exists public.messages (
  id         bigint generated always as identity primary key,
  name       text not null,
  contact    text not null,
  service    text default '',
  message    text not null,
  created_at timestamptz not null default now()
);

create table if not exists public.gallery (
  id         bigint generated always as identity primary key,
  title      text not null,
  category   text not null check (category in ('graphics', 'video', 'photography', 'web', 'healthcare')),
  image      text not null,   -- public URL of the uploaded photo
  url        text default '',
  created_at timestamptz not null default now()
);

-- Row Level Security ON
alter table public.messages enable row level security;
alter table public.gallery  enable row level security;

-- Policies: koi bhi gallery dekh sakta hai (public read)
drop policy if exists "public read gallery" on public.gallery;
create policy "public read gallery"
  on public.gallery for select using (true);

-- Policies: koi bhi contact message bhej sakta hai (anon insert)
drop policy if exists "anon insert messages" on public.messages;
create policy "anon insert messages"
  on public.messages for insert to anon with check (true);

-- Policies: sirf login admin (authenticated) messages/gallery manage karega
drop policy if exists "admin manage messages" on public.messages;
create policy "admin manage messages"
  on public.messages for all to authenticated using (true) with check (true);

drop policy if exists "admin manage gallery" on public.gallery;
create policy "admin manage gallery"
  on public.gallery for all to authenticated using (true) with check (true);

-- Photo storage bucket (public)
insert into storage.buckets (id, name, public)
values ('gallery', 'gallery', true)
on conflict (id) do nothing;

-- Storage policies: photos sab dekh sakte hain, sirf admin upload/delete karega
drop policy if exists "public read gallery files" on storage.objects;
create policy "public read gallery files"
  on storage.objects for select using (bucket_id = 'gallery');

drop policy if exists "admin upload gallery files" on storage.objects;
create policy "admin upload gallery files"
  on storage.objects for insert to authenticated with check (bucket_id = 'gallery');

drop policy if exists "admin delete gallery files" on storage.objects;
create policy "admin delete gallery files"
  on storage.objects for delete to authenticated using (bucket_id = 'gallery');

-- ============================================================
--  MIGRATION (sirf un logon ke liye jinhon ne pehle se schema
--  chala rakha hai): healthcare category allow karne ke liye
--  SQL Editor me ye 2 lines chala dein.
-- ============================================================
alter table public.gallery drop constraint if exists gallery_category_check;
alter table public.gallery add constraint gallery_category_check
  check (category in ('graphics', 'video', 'photography', 'web', 'healthcare'));
