module.exports = async function handler(_request, response) {
  const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL || process.env.SUPABASE_URL || '';
  const supabaseAnonKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY || process.env.SUPABASE_ANON_KEY || '';
  const portalEnabled = process.env.CLIENT_PORTAL_ENABLED === 'true';
  response.setHeader('Cache-Control', 'no-store');
  response.status(200).json({ supabaseUrl, supabaseAnonKey, portalEnabled });
};
