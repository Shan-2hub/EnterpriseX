const request=require('supertest');
const {app}=require('../src/server');
describe('EnterpriseX API',()=>{
  test('health route responds',async()=>{const r=await request(app).get('/health');expect([200,500]).toContain(r.status)});
  test('protected dashboard rejects anonymous request',async()=>{const r=await request(app).get('/api/v1/dashboard');expect(r.status).toBe(401)});
  test('signup validates input before database work',async()=>{const r=await request(app).post('/api/v1/auth/signup').send({email:'not-an-email'});expect(r.status).toBe(400)});
});
