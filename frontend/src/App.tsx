import { Route, Routes } from "react-router-dom";
import AppLayout from "@/layouts/AppLayout";
import HealthPage from "@/pages/HealthPage";
import HomePage from "@/pages/HomePage";

export default function App() {
  return (
    <Routes>
      <Route element={<AppLayout />}>
        <Route index element={<HomePage />} />
        <Route path="health" element={<HealthPage />} />
      </Route>
    </Routes>
  );
}
