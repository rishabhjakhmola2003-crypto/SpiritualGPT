const API_URL = 'http://127.0.0.1:8000/ask'

export async function askQuestion(question) {
  const response = await fetch(API_URL, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ question }),
  })

  if (!response.ok) {
    throw new Error('Unable to get an answer right now.')
  }

  return response.json()
}
