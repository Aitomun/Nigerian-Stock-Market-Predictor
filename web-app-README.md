# Web App (React)

Start with Vite for speed:

```bash
npm create vite@latest web-app -- --template react
cd web-app
npm install
npm install axios
```

Create `.env` in `web-app/`:
```
VITE_API_URL=http://127.0.0.1:5000/api/v1
```

Use in code:
```js
import axios from 'axios';
const api = import.meta.env.VITE_API_URL;

export async function fetchTodayPick() {
  const { data } = await axios.get(`${api}/recommend`);
  return data;
}
```

Deploy to Vercel/Netlify and update `VITE_API_URL` to your hosted API.
