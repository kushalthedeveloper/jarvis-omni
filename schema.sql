create table if not exists public.device_commands (
  id uuid primary key default gen_random_uuid(),
  target_device text not null check (target_device in ('pc', 'phone')),
  command_type text not null,
  payload jsonb not null default '{}'::jsonb,
  voice_verified boolean not null default false,
  status text not null default 'pending' check (status in ('pending', 'running', 'done', 'rejected')),
  result_text text,
  created_at timestamptz not null default now()
);

alter publication supabase_realtime add table public.device_commands;

alter table public.device_commands enable row level security;

create policy "Allow authenticated owner commands"
on public.device_commands
for all
using (auth.role() = 'authenticated')
with check (auth.role() = 'authenticated');
