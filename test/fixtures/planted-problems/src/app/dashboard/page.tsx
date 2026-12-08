'use client';

import { useEffect, useState } from 'react';
import { supabase, supabaseAdmin } from '@/lib/supabase';

export default function Dashboard() {
  const [bookings, setBookings] = useState<any[]>([]);
  const [isAdmin, setIsAdmin] = useState(false);

  useEffect(() => {
    supabase.auth.getUser().then(({ data }) => {
      setIsAdmin(data.user?.email?.endsWith('@brightsmile.example') ?? false);
    });
    // @ts-ignore
    supabaseAdmin.from('bookings').select('*').then(({ data }) => setBookings(data));
  }, []);

  if (!isAdmin) return <p>Not allowed</p>;

  return (
    <ul>
      {bookings.map((b) => (
        <li key={b.id}>
          {b.patient_name} · {b.phone} · {b.notes}
        </li>
      ))}
    </ul>
  );
}
