const { once } = require('node:events');
const { createServer } = require('node:http');

test('fetches a widget catalog in Jest', async () => {
  const server = createServer((_request, response) => {
    response.end('["sprocket"]');
  }).listen(0, '127.0.0.1');
  await once(server, 'listening');

  try {
    const response = await fetch(`http://127.0.0.1:${server.address().port}/widgets`);
    expect(await response.json()).toEqual(['sprocket']);
  } finally {
    await server[Symbol.asyncDispose]();
  }
});
