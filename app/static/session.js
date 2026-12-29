"use strict";

let authClientPromise = null;

function getAuthClient() {
  if (!authClientPromise) {
    authClientPromise = initializeAuthClient().catch((error) => {
      authClientPromise = null;
      throw error;
    });
  }

  return authClientPromise;
}

async function initializeAuthClient() {
  const response = await fetch("/api/v1/auth/config");

  if (!response.ok) {
    throw new Error("Unable to initialize authentication.");
  }

  const config = await response.json();

  return window.supabase.createClient(config.url, config.publishable_key);
}

async function getSession() {
  const client = await getAuthClient();

  const { data, error } = await client.auth.getSession();

  if (error) {
    throw error;
  }

  return data.session;
}
