import { once } from 'node:events';
import { createServer } from 'node:http';
import { expect, test } from 'vitest';

test('fetches inventory availability in Vitest', async () => {
  const server = createServer((_request, response) => {
    response.end('{"available":3}');
  }).listen(0, '127.0.0.1');
  await once(server, 'listening');

  try {
    const response = await fetch(`http://127.0.0.1:${server.address().port}/inventory`);
    expect(await response.json()).toEqual({ available: 3 });
  } finally {
    await server[Symbol.asyncDispose]();
  }
});
