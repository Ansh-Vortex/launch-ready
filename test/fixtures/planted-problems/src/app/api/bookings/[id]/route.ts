import { NextResponse } from 'next/server';
import { supabaseAdmin } from '@/lib/supabase';

export async function GET(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const { data, error } = await supabaseAdmin.from('bookings').select('*').eq('id', id).single();
  if (error) {
    return NextResponse.json({ error: error.message, stack: new Error().stack }, { status: 500 });
  }
  return NextResponse.json(data);
}
