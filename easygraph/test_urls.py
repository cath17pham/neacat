from django.test import SimpleTestCase
from django.urls import resolve, reverse
from easygraph import views


class URLsTestCase(SimpleTestCase):
    def test_index_url_resolves(self):
        """Test that the index URL maps to the correct view."""
        url = reverse("index")
        self.assertEqual(resolve(url).func, views.index)

    def test_dfs_url_resolves(self):
        """Test that the DFS URL maps to the correct view."""
        url = reverse("dfs")
        self.assertEqual(resolve(url).func, views.dfs)

    def test_bfs_url_resolves(self):
        """Test that the BFS URL maps to the correct view."""
        url = reverse("bfs")
        self.assertEqual(resolve(url).func, views.bfs)

    def test_dijkstra_url_resolves(self):
        """Test that the Dijkstra URL maps to the correct view."""
        url = reverse("dijkstra")
        self.assertEqual(resolve(url).func, views.dijkstra)

    def test_get_vertices_url_resolves(self):
        """Test that the get_vertices URL maps to the correct view."""
        url = reverse("get_vertices", args=[1])
        self.assertEqual(resolve(url).func, views.get_vertices)

    def test_get_edges_url_resolves(self):
        """Test that the get_edges URL maps to the correct view."""
        url = reverse("get_edges", args=[1])
        self.assertEqual(resolve(url).func, views.get_edges)
