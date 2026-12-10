const fs = require('fs');
const path = require('path');
const { Client } = require('pg');
const schema = process.env.DB_SCHEMA || 'enterprisex';
if (!/^[a-zA-Z_][a-zA-Z0-9_]*$/.test(schema)) throw new Error('Invalid DB_SCHEMA');
(async () => {
  const client = new Client({ connectionString: process.env.DATABASE_URL });
  await client.connect();
  try {
    await client.query(`CREATE SCHEMA IF NOT EXISTS ${schema}`);
    await client.query(`SET search_path TO ${schema}, public`);
    const sql = fs.readFileSync(path.join(__dirname, '../migrations/001_core.sql'), 'utf8');
    await client.query(sql);
    console.log(`EnterpriseX schema ready: ${schema}`);
  } finally {
    await client.end();
  }
})().catch(e => { console.error('EnterpriseX migration failed:', e.message); process.exit(1); });
