import { useState, useEffect } from 'react';
import './App.css';
import {
BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid
} from 'recharts';

function App() {
  const [genes, setGenes] = useState([]);
  const [minExpression, setMinExpression] = useState(0);
  const [debouncedMinExpression, setDebouncedMinExpression] = useState(0); // The "Buffer"
  const [condition, setCondition] = useState("");
  const [stats, setStats] = useState({ avg_expression: 0, top_gene: "" });
  const [topGene, setTopGene] = useState({});

  useEffect(() => {
    const handler = setTimeout(() => {
         setDebouncedMinExpression(minExpression);
    }, 500);

    return () => {
      clearTimeout(handler);
    };
  }, [minExpression]);


  useEffect(() => {
    fetchData();
  }, [debouncedMinExpression, condition]);


  const fetchData = async () => {
    try {
      const url = `http://127.0.0.1:5000/api/genes?min_expression=${debouncedMinExpression}&condition=${condition}`;
      const geneRes = await fetch(url);
      const geneData = await geneRes.json();
      setGenes(geneData);

      const statsRes = await fetch('http://127.0.0.1:5000/api/stats');
      const statsData = await statsRes.json();
      setStats(statsData);

      const topRes = await fetch('http://127.0.0.1:5000/api/top-gene');
      const topData = await topRes.json();
      setTopGene(topData);

    } catch (error) {
      console.error("Error connecting to backend:", error);
    }
  };

  return (
    <div className="App">
      <h1>🧬 Gene Expression Dashboard</h1>
      
      <div className="stats-banner">
        <p><strong>Average Expression:</strong> {stats.avg_expression}</p>
        <p><strong>Top Gene:</strong> {stats.top_gene}</p>
      </div>

      <div className="filter-section">
        <label>Filter by Minimum Expression: </label>
        <input 
          type="number" 
          value={minExpression} 
          onChange={(e) => setMinExpression(Number(e.target.value))} 
        />

        <label> Condition: </label>
        <select onChange={(e) => setCondition(e.target.value)}>
          <option value= ""> All </option>
          <option value= "cancer"> Cancer </option>
          <option value= "normal" > Normal </option>
        </select>
      </div>

      <BarChart width={600} height={300} data={genes}>
        <CartesianGrid strokeDasharray="3 3"/>
        <XAxis dataKey= "gene_name" />
        <YAxis />
        <Tooltip />
        <Bar dataKey="expression" fill="#1976d2"/>
      </BarChart>
      
      <table>
        <thead>
          <tr>
            <th>Gene Name</th>
            <th>Expression Level</th>
            <th>Condition</th>
          </tr>
        </thead>
        <tbody>
          {genes.map((g) => (
            <tr key={g.gene_name}>
              <td>{g.gene_name}</td>
              <td>{g.expression}</td>
              <td>{g.condition}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default App;