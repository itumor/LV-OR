import unittest
from plan import solve,skills,task_labels
class Check(unittest.TestCase):
 def test_minimum(self):
    p,t,_=solve()
    self.assertEqual([sum(k in v for v in p.values()) for k in skills],[5,4,2,2])
    self.assertEqual(sum(map(len,p.values())),sum(t.values()))
    self.assertEqual(set(p[13]+p[14]),set(skills))
 def test_caps(self):
    for cap in (0,10,20,30,40):
        p,_,_=solve(minutes=cap)
        self.assertTrue(all(len(v)*10<=cap for v in p.values()))
        self.assertEqual(sum(map(len,p.values())),min(13,cap//10*5))
 def test_pause(self):
    p,t,_=solve([(13,'W',4),(14,'W',5)],14)
    self.assertEqual(t['W'],0)
    self.assertFalse(any('W' in v for v in p.values()))
 def test_relapse(self):
    p,t,_=solve([(13,'S',5),(14,'S',1)],14)
    self.assertEqual(t['S'],4)
    self.assertNotIn('S',p[14])
    self.assertLessEqual(len(p[14]),2)
 def test_unseen_tasks(self):
    labels=task_labels({14:['W','L'],15:['L'],16:['L']},{'W':[2],'L':[1]})
    self.assertEqual(labels[14],['Writing (W2)','Listening (L2)'])
    self.assertEqual(labels[16],['Listening (fresh)'])
 def test_invalid(self):
    for rows in [[(13,'W',6)],[(13,'S',2)]*2,[(14,'W',1)]]:
        with self.assertRaises(ValueError): solve(rows)
if __name__=='__main__': unittest.main()
