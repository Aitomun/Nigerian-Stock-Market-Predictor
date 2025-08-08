# Mobile App (React Native via Expo)

```bash
npm install -g expo-cli
npx create-expo-app mobile-app
cd mobile-app
npm install axios
```

Create `.env` support or set constant:
```js
// config.js
export const API_URL = "http://127.0.0.1:5000/api/v1";
```

Use in a screen:
```js
import { useEffect, useState } from 'react';
import { View, Text } from 'react-native';
import axios from 'axios';
import { API_URL } from './config';

export default function Home() {
  const [pick, setPick] = useState(null);
  useEffect(() => {
    axios.get(`${API_URL}/recommend`).then(res => setPick(res.data));
  }, []);
  return (
    <View style={{ padding: 24 }}>
      <Text>{pick ? `${pick.stock} — ${pick.signal}` : 'Loading...'}</Text>
    </View>
  );
}
```

When your API is deployed, replace `API_URL` with your hosted URL.
