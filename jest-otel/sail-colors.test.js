const { once } = require('node:events');
const { createServer } = require('node:http');

test('lists sail colors from the dye catalog', async () => {
  const server = createServer((_request, response) => {
    response.end('["indigo", "coral"]');
  }).listen(0, '127.0.0.1');
  await once(server, 'listening');

  try {
    const response = await fetch(`http://127.0.0.1:${server.address().port}/sail-colors`);
    expect(await response.json()).toEqual(['indigo', 'coral']);
  } finally {
    await server[Symbol.asyncDispose]();
  }
});
