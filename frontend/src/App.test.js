import { render, screen } from '@testing-library/react';
import App from './App';

test('renders detector heading', () => {
  render(<App />);
  const heading = screen.getByText(/detect cards from still images and live camera frames/i);
  expect(heading).toBeInTheDocument();
});
