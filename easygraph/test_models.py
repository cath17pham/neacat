from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import Graph, Vertex, Edge

# Constants
GRAPH_DFS_NAME = "graph_dfs"
GRAPH_BFS_NAME = "graph_bfs"
GRAPH_DIJKSTRA_NAME = "graph_dijkstra"
GRAPH_DESC = "Test graph description"
GRAPH_DFS_CATEGORY = "DFS"
GRAPH_BFS_CATEGORY = "BFS"
GRAPH_DIJKSTRA_CATEGORY = "Dijkstra"

VERTEX_A_LABEL = "A"
VERTEX_B_LABEL = "B"
VERTEX_C_LABEL = "C"
VERTEX_D_LABEL = "D"


class GraphTestCase(TestCase):
    def setUp(self):
        """Set up test data for Graph model."""
        self.gdfs = Graph.objects.create(
            name=GRAPH_DFS_NAME, category=GRAPH_DFS_CATEGORY, desc=GRAPH_DESC, undirected=True
        )
        self.gbfs = Graph.objects.create(
            name=GRAPH_BFS_NAME, category=GRAPH_BFS_CATEGORY, desc=GRAPH_DESC, undirected=False
        )
        self.gdijkstra = Graph.objects.create(
            name=GRAPH_DIJKSTRA_NAME, category=GRAPH_DIJKSTRA_CATEGORY, desc=GRAPH_DESC, undirected=False
        )

    def test_graph_creation(self):
        """Test that graphs are correctly created and stored in the database"""
        gdfs = Graph.objects.get(name=GRAPH_DFS_NAME)
        gbfs = Graph.objects.get(name=GRAPH_BFS_NAME)
        gdijkstra = Graph.objects.get(name=GRAPH_DIJKSTRA_NAME)

        self.assertEqual(gdfs.category, GRAPH_DFS_CATEGORY)
        self.assertEqual(gbfs.category, GRAPH_BFS_CATEGORY)
        self.assertEqual(gdijkstra.category, GRAPH_DIJKSTRA_CATEGORY)

        self.assertTrue(gdfs.undirected)
        self.assertFalse(gbfs.undirected)
        self.assertFalse(gdijkstra.undirected)

        # Ensure that there are exactly three graph objects in the database
        self.assertEqual(Graph.objects.count(), 3)


class VertexTestCase(TestCase):
    def setUp(self):
        """Set up test data for Vertex model."""
        self.graph = Graph.objects.create(name=GRAPH_DIJKSTRA_NAME, category=GRAPH_DIJKSTRA_CATEGORY, desc=GRAPH_DESC)
        self.vertex_a = Vertex.objects.create(graph=self.graph, label=VERTEX_A_LABEL)
        self.vertex_b = Vertex.objects.create(graph=self.graph, label=VERTEX_B_LABEL)

    def test_vertex_creation(self):
        """Test that vertices are correctly created and associated with a graph"""
        vertex_a = Vertex.objects.get(label=VERTEX_A_LABEL)
        vertex_b = Vertex.objects.get(label=VERTEX_B_LABEL)

        self.assertEqual(vertex_a.graph, self.graph)
        self.assertEqual(vertex_b.graph, self.graph)

        # Ensure that there are exactly two vertices in the database
        self.assertEqual(Vertex.objects.count(), 2)

    def test_vertex_unique_constraint(self):
        """Test that duplicate vertex labels in the same graph are not allowed"""
        with self.assertRaises(Exception):  # IntegrityError or ValidationError
            Vertex.objects.create(graph=self.graph, label=VERTEX_A_LABEL)


class EdgeTestCase(TestCase):
    def setUp(self):
        """Set up test data for Edge model."""
        self.graph_dijkstra = Graph.objects.create(name=GRAPH_DIJKSTRA_NAME, category=GRAPH_DIJKSTRA_CATEGORY, desc=GRAPH_DESC, undirected=False)
        self.graph_undirected = Graph.objects.create(name=GRAPH_DFS_NAME, category=GRAPH_DFS_CATEGORY, desc=GRAPH_DESC, undirected=True)

        self.vertex_a = Vertex.objects.create(graph=self.graph_dijkstra, label=VERTEX_A_LABEL)
        self.vertex_b = Vertex.objects.create(graph=self.graph_dijkstra, label=VERTEX_B_LABEL)
        self.vertex_c = Vertex.objects.create(graph=self.graph_undirected, label=VERTEX_C_LABEL)
        self.vertex_d = Vertex.objects.create(graph=self.graph_undirected, label=VERTEX_D_LABEL)

    def test_edge_creation(self):
        """Test that edges are correctly created and associated with a graph"""
        edge = Edge.objects.create(vertex_from=self.vertex_a, vertex_to=self.vertex_b, weight=5)

        self.assertEqual(edge.vertex_from, self.vertex_a)
        self.assertEqual(edge.vertex_to, self.vertex_b)
        self.assertEqual(edge.weight, 5)

        # Ensure that there is exactly one edge in the database
        self.assertEqual(Edge.objects.count(), 1)

    def test_edge_unique_constraint(self):
        """Test that duplicate edges are not allowed"""
        Edge.objects.create(vertex_from=self.vertex_a, vertex_to=self.vertex_b, weight=3)
        with self.assertRaises(Exception):  # IntegrityError or ValidationError
            Edge.objects.create(vertex_from=self.vertex_a, vertex_to=self.vertex_b, weight=10)

    def test_edge_same_graph_validation(self):
        """Test that edges cannot connect vertices from different graphs"""
        vertex_x = Vertex.objects.create(graph=self.graph_undirected, label="X")

        with self.assertRaises(ValidationError):
            Edge.objects.create(vertex_from=self.vertex_a, vertex_to=vertex_x, weight=1)

    def test_edge_undirected_constraint(self):
        """Test that undirected graphs do not allow reverse edges"""
        # Create initial edge
        Edge.objects.create(vertex_from=self.vertex_c, vertex_to=self.vertex_d, weight=2)

        # Attempt to create a reverse edge, should raise a ValidationError
        with self.assertRaises(ValidationError):
            Edge.objects.create(vertex_from=self.vertex_d, vertex_to=self.vertex_c, weight=4)
