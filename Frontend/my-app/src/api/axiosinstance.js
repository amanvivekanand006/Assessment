import axios from "axios";

const baseURLs = {
  api_instance: "http://127.0.0.1:8000/", 
};

const createInstance = (baseURLKey) => {
  const baseURL = baseURLs[baseURLKey];
  if (!baseURL) {
    throw new Error(`Base URL key ${baseURLKey} not found in baseURLs.`);
  }

  return axios.create({
    baseURL,
  });
};

export default createInstance;