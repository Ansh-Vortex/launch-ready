'use client';

import { useState } from 'react';

const testimonials = [
  { name: 'John Doe', text: 'Lorem ipsum dolor sit amet, the best clinic ever!' },
  { name: 'Jane Smith', text: 'Trusted by 10,000+ happy patients.' },
];

export default function Home() {
  const [email, setEmail] = useState('');

  async function book(serviceName: string, price: number) {
    const res = await fetch('/api/checkout', {
      method: 'POST',
      body: JSON.stringify({ serviceName, price }),
    });
    const { url } = await res.json();
    window.location.href = url;
  }

  return (
    <main>
      <img src="https://via.placeholder.com/1200x600" />
      <h1>Bright Smile Dental</h1>
      <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>

      <div onClick={() => book('Cleaning', 8000)} style={{ color: '#bbb' }}>
        Book a cleaning ($80)
      </div>

      <section>
        {testimonials.map((t) => (
          <blockquote key={t.name}>
            {t.text} — {t.name}
          </blockquote>
        ))}
      </section>

      <form
        onSubmit={(e) => {
          e.preventDefault();
          alert('Thanks for subscribing!');
        }}
      >
        <input placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} />
        <button>Subscribe</button>
      </form>

      <footer>
        <a href="https://twitter.com/yourcompany">Twitter</a>
      </footer>
    </main>
  );
}
