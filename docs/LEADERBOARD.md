# Online leaderboard

The game has a built-in WORLD and TODAY (Daily Run) leaderboard. It is live: it points at the Supabase project `vrfhatowwplzunsgpwzl`. If the URL or key is blanked out, the tabs hide and High Scores shows only THIS DEVICE.

The backend is a free [Supabase](https://supabase.com) project (Postgres plus a REST API, no server code).

## 1. Create the table

In the Supabase dashboard, open **SQL Editor** and run:

```sql
create table public.scores (
  id bigint generated always as identity primary key,
  name text not null check (char_length(name) between 1 and 3),
  score integer not null check (score between 1 and 50000000),
  room integer not null check (room between 1 and 999),
  mode text not null check (mode in ('endless', 'daily')),
  day text not null check (char_length(day) = 10),
  created_at timestamptz not null default now()
);
create index scores_board on public.scores (mode, day, score desc);
alter table public.scores enable row level security;
create policy "anyone can read" on public.scores for select to anon, authenticated using (true);
create policy "anyone can submit" on public.scores for insert to anon, authenticated with check (true);
grant select, insert on public.scores to anon, authenticated;
```

Scores can be added but never edited or deleted from the game; there is no update or delete grant.

## 2. Point the game at it

In **Project Settings → API Keys**, copy the Project URL and the **publishable** key (`sb_publishable_…`). The publishable key is meant to be public. Never put the secret key (`sb_secret_…`) in the game. Then set them at the top of the leaderboard section in `web/index.html`:

```js
const LB = Object.assign({ url: 'https://YOUR-PROJECT.supabase.co', key: 'sb_publishable_…' }, window.VOLTEDGE_LB || {});
```

Push to `main`. The Pages site and the next release pick it up.

## Notes

- Cheated runs (Ultimate mode gameplay cheats) are never submitted.
- Scores that don't make the local top 10 are submitted under the last initials you entered.
- This is an arcade-style board with no anti-cheat. Moderate it from the Supabase table editor if needed.
