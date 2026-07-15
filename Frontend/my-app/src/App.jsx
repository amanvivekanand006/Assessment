import { useState } from 'react'
import DisagreementsDashboard from './Components/Dashboard'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
      <DisagreementsDashboard/>
    </>
  )
}

export default App
