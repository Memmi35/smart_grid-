import { Typography, Box, Card, CardContent } from '@mui/material';

export default function SystemHealth() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom fontWeight="bold">
        System Health & Alerts
      </Typography>
      <Card>
        <CardContent>
          <Typography variant="body1">
            System monitoring dashboard with alerts, thresholds, and notification management.
          </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}
