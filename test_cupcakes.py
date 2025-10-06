import os
from app import app
from models import db, connect_db, Cupcake
import unittest


# Use a separate test DB
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql:///cupcakes_test'
app.config['TESTING'] = True


class CupcakeViewsTestCase(unittest.TestCase):
def setUp(self):
with app.app_context():
db.drop_all()
db.create_all()
c = Cupcake(flavor='Test', size='Medium', rating=5.0, image=None)
db.session.add(c)
db.session.commit()
self.cupcake_id = c.id


self.client = app.test_client()


def tearDown(self):
with app.app_context():
db.session.remove()
db.drop_all()


def test_list_cupcakes(self):
resp = self.client.get('/api/cupcakes')
self.assertEqual(resp.status_code, 200)
data = resp.get_json()
self.assertIn('cupcakes', data)
self.assertEqual(len(data['cupcakes']), 1)


def test_get_cupcake(self):
resp = self.client.get(f'/api/cupcakes/{self.cupcake_id}')
self.assertEqual(resp.status_code, 200)
data = resp.get_json()
self.assertIn('cupcake', data)
self.assertEqual(data['cupcake']['flavor'], 'Test')


def test_create_cupcake(self):
new = {'flavor': 'Mint', 'size': 'Small', 'rating': 4.2}
resp = self.client.post('/api/cupcakes', json=new)
self.assertEqual(resp.status_code, 201)
data = resp.get_json()
self.assertIn('cupcake', data)
self.assertEqual(data['cupcake']['flavor'], 'Mint')


def test_patch_cupcake(self):
upd = {'flavor': 'Updated', 'size': 'Large', 'rating': 3.3, 'image': 'http://x'}
resp = self.client.patch(f'/api/cupcakes/{self.cupcake_id}', json=upd)
self.assertEqual(resp.status_code, 200)
data = resp.get_json()
self.assertEqual(data['cupcake']['flavor'], 'Updated')


def test_delete_cupcake(self):
resp = self.client.delete(f'/api/cupcakes/{self.cupcake_id}')
self.assertEqual(resp.status_code, 200)
data = resp.get_json()
unittest.main()