from django.test import TestCase, Client
from django.urls import reverse
from .models import Graph, Vertex, Edge

# Constants for test data
GRAPH_DFS_NAME = "graph_dfs"
GRAPH_BFS_NAME = "graph_bfs"
GRAPH_DIJKSTRA_NAME = "graph_dijkstra"
GRAPH_DESC = "Test graph description"
GRAPH_DFS_CATEGORY = "dfs"
GRAPH_BFS_CATEGORY = "bfs"
GRAPH_DIJKSTRA_CATEGORY = "dijkstra"

VERTEX_A_LABEL = "A"
VERTEX_B_LABEL = "B"
VERTEX_C_LABEL = "C"
VERTEX_D_LABEL = "D"


class ViewsTestCase(TestCase):
    def setUp(self):
        """Set up test data before each test."""
        self.client = Client()
        
        # Create Graphs
        self.graph_dfs = Graph.objects.create(name=GRAPH_DFS_NAME, category=GRAPH_DFS_CATEGORY, desc=GRAPH_DESC, undirected=True)
        self.graph_bfs = Graph.objects.create(name=GRAPH_BFS_NAME, category=GRAPH_BFS_CATEGORY, desc=GRAPH_DESC, undirected=False)
        self.graph_dijkstra = Graph.objects.create(name=GRAPH_DIJKSTRA_NAME, category=GRAPH_DIJKSTRA_CATEGORY, desc=GRAPH_DESC, undirected=False)

        # Create Vertices
        self.vertex_a = Vertex.objects.create(graph=self.graph_dfs, label=VERTEX_A_LABEL)
        self.vertex_b = Vertex.objects.create(graph=self.graph_dfs, label=VERTEX_B_LABEL)
        self.vertex_c = Vertex.objects.create(graph=self.graph_dijkstra, label=VERTEX_C_LABEL)
        self.vertex_d = Vertex.objects.create(graph=self.graph_dijkstra, label=VERTEX_D_LABEL)

        # Create Edges
        self.edge_1 = Edge.objects.create(vertex_from=self.vertex_a, vertex_to=self.vertex_b, weight=5)
        self.edge_2 = Edge.objects.create(vertex_from=self.vertex_c, vertex_to=self.vertex_d, weight=3)

    def test_index_view(self):
        """Test index page loads successfully."""
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "easygraph/index.html")

    def test_dfs_view(self):
        """Test dfs page loads and contains correct graphs."""
        response = self.client.get(reverse("dfs"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "easygraph/dfs.html")
        self.assertContains(response, GRAPH_DFS_NAME)

    def test_bfs_view(self):
        """Test bfs page loads and contains correct graphs."""
        response = self.client.get(reverse("bfs"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "easygraph/bfs.html")
        self.assertContains(response, GRAPH_BFS_NAME)

    def test_dijkstra_view(self):
        """Test dijkstra page loads and contains correct graphs."""
        response = self.client.get(reverse("dijkstra"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "easygraph/dijkstra.html")
        self.assertContains(response, GRAPH_DIJKSTRA_NAME)

    def test_get_vertices_view(self):
        """Test fetching vertices for a graph."""
        response = self.client.get(reverse("get_vertices", args=[self.graph_dfs.id]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, [
            {"id": self.vertex_a.id, "label": VERTEX_A_LABEL},
            {"id": self.vertex_b.id, "label": VERTEX_B_LABEL},
        ])

    def test_get_edges_view(self):
        """Test fetching edges for a graph."""
        response = self.client.get(reverse("get_edges", args=[self.graph_dijkstra.id]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, [
            {"id": self.edge_2.id, "vertex_from": self.vertex_c.id, "vertex_to": self.vertex_d.id, "weight": 3}
        ])
